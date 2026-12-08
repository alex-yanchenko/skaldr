from collections import Counter
from collections.abc import Sequence
from typing import Annotated, Final, get_args

from pydantic import Field, model_validator

from skaldr.frozen_model import FrozenModel
from skaldr.patterns import SLUG_PATTERN
from skaldr.publish_block.jira import JiraTarget
from skaldr.publish_block.notion import NotionTarget
from skaldr.publish_block.slack import SlackTarget
from skaldr.publish_block.target import Location, TargetBase

NOT_A_SECTION = "which is not the id of a top-level section (a section is named by its `id:`)"

_AnyPublishTarget = NotionTarget | JiraTarget | SlackTarget
PublishTarget = Annotated[_AnyPublishTarget, Field(discriminator="to")]
PUBLISH_TARGET_TYPES: Final[tuple[type[TargetBase], ...]] = get_args(_AnyPublishTarget)


class Publish(FrozenModel):
    doc_id: str = Field(
        min_length=2,
        pattern=rf"^{SLUG_PATTERN}$",
        description="The document's identity in every target, stamped on each page and issue it creates: "
        "at least two characters, lowercase letters and digits joined by single hyphens.",
    )
    targets: list[PublishTarget] = Field(
        description="One entry per place the document publishes to; each is built from the document on "
        "its own. An empty list retires the document: publishing archives every item it created and "
        "releases every page it wrote into.",
    )

    @model_validator(mode="after")
    def _validate_distinct_locations(self) -> "Publish":
        first_target_at: dict[Location, int] = {}
        for position, target in enumerate(self.targets, start=1):
            location = target.place_key()
            if location in first_target_at:
                raise ValueError(
                    f"publish targets {first_target_at[location]} and {position} both write to "
                    f"{target.place_label()}"
                )
            first_target_at[location] = position
        return self


def _duplicates(ids: Sequence[str]) -> list[str]:
    return [section_id for section_id, count in Counter(ids).items() if count > 1]


def _from_errors(target_label: str, target: TargetBase, known_section_ids: set[str]) -> list[str]:
    chosen = target.from_sections or []
    return [
        *(
            f"{target_label} lists '{section_id}' more than once in `from`"
            for section_id in _duplicates(chosen)
        ),
        *(
            f"{target_label} is built from '{section_id}', {NOT_A_SECTION}"
            for section_id in chosen
            if section_id not in known_section_ids
        ),
    ]


def _split_error(
    target_label: str, target: TargetBase, section_id: str, known_section_ids: set[str]
) -> str | None:
    if section_id not in known_section_ids:
        return f"{target_label} splits on '{section_id}', {NOT_A_SECTION}"
    if target.from_sections is not None and section_id not in target.from_sections:
        return f"{target_label} splits on '{section_id}', which its `from` list leaves out"
    return None


def _split_errors(target_label: str, target: TargetBase, known_section_ids: set[str]) -> list[str]:
    unique_errors = (
        _split_error(target_label, target, section_id, known_section_ids)
        for section_id in dict.fromkeys(target.split)
    )
    return [
        *(
            f"{target_label} lists '{section_id}' more than once in `split`"
            for section_id in _duplicates(target.split)
        ),
        *(error for error in unique_errors if error is not None),
    ]


def _override_errors(target_label: str, target: TargetBase) -> list[str]:
    return [
        f"{target_label} overrides '{section_id}', which is not one of its split sections"
        for section_id in target.overrides
        if section_id not in target.split
    ]


def _block_without_an_item(index: int, section_id: str | None) -> str:
    return f"blocks[{index}]" if section_id is None else f"section '{section_id}' (blocks[{index}])"


def _in_words(names: Sequence[str]) -> str:
    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"


def _sections_only_errors(
    target_label: str, target: TargetBase, top_level_section_ids: Sequence[str | None]
) -> list[str]:
    if target.document_item:
        return []
    if not target.split:
        return [
            f"{target_label} has `document_item: false`, so it publishes only its split sections, and its "
            "`split` names none"
        ]
    kept = [
        (index, section_id)
        for index, section_id in enumerate(top_level_section_ids)
        if target.from_sections is None or section_id in target.from_sections
    ]
    left_over = [
        _block_without_an_item(index, section_id)
        for index, section_id in kept
        if section_id not in target.split
    ]
    if not left_over:
        return []
    return [
        f"{target_label} has `document_item: false`, so {_in_words(left_over)} would have no item to go on; "
        "add each section to `split`, or list only the split sections in `from` to leave the rest out"
    ]


def section_choice_errors(publish: Publish, top_level_section_ids: Sequence[str | None]) -> list[str]:
    known_section_ids = {section_id for section_id in top_level_section_ids if section_id is not None}
    errors: list[str] = []
    for position, target in enumerate(publish.targets, start=1):
        target_label = f"publish target {position} ({target.to})"
        errors += _from_errors(target_label, target, known_section_ids)
        errors += _split_errors(target_label, target, known_section_ids)
        errors += _override_errors(target_label, target)
        errors += _sections_only_errors(target_label, target, top_level_section_ids)
    return errors
