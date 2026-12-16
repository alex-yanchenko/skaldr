# Changelog

## [4.5.0](https://github.com/alex-yanchenko/skaldr/compare/v4.4.0...v4.5.0) (2026-12-16)


### Features

* **matrix:** link cells to their proof and take a card's share within one column ([#269](https://github.com/alex-yanchenko/skaldr/issues/269)) ([8f9647e](https://github.com/alex-yanchenko/skaldr/commit/8f9647ee5a3fe62c18bb31d2fc3e5447d99a33e0))

## [4.4.0](https://github.com/alex-yanchenko/skaldr/compare/v4.3.1...v4.4.0) (2026-12-08)


### Features

* **publish:** publish split sections as sibling items under an existing parent with document_item: false ([#267](https://github.com/alex-yanchenko/skaldr/issues/267)) ([c30ca2d](https://github.com/alex-yanchenko/skaldr/commit/c30ca2d61d6a12d79c189e090a77661777600e1c))

## [4.3.1](https://github.com/alex-yanchenko/skaldr/compare/v4.3.0...v4.3.1) (2026-11-12)


### Bug Fixes

* **docs:** match the docs to the code, reach every guide section and even out export labels ([#262](https://github.com/alex-yanchenko/skaldr/issues/262)) ([d276836](https://github.com/alex-yanchenko/skaldr/commit/d276836ccaaf57ce4d43b0468487930f3981ab8c))
* **publish:** write nothing on a dry run and judge ownership by one rule everywhere ([#264](https://github.com/alex-yanchenko/skaldr/issues/264)) ([aaf800b](https://github.com/alex-yanchenko/skaldr/commit/aaf800ba073b1902a9cf9a280bdcb89382eded81))
* **security:** harden skaldr against untrusted documents, repositories and pages ([#261](https://github.com/alex-yanchenko/skaldr/issues/261)) ([585120a](https://github.com/alex-yanchenko/skaldr/commit/585120ab519d4c7793b1c4106dde7056f93423e7))


### Code Refactoring

* **export:** one export path, shared canvas limits and a tighter test suite ([#265](https://github.com/alex-yanchenko/skaldr/issues/265)) ([b766eb0](https://github.com/alex-yanchenko/skaldr/commit/b766eb0e35013c9947a4b25c629ef413e57cfc3a))

## [4.3.0](https://github.com/alex-yanchenko/skaldr/compare/v4.2.0...v4.3.0) (2026-10-28)


### Features

* **export:** colour notion pie and xy charts as the page and the github export do ([#255](https://github.com/alex-yanchenko/skaldr/issues/255)) ([ce910b7](https://github.com/alex-yanchenko/skaldr/commit/ce910b753b62a064b0f4ff698c8a895df7dc01dd))
* **render:** give tables, the comparison and the matrix a quieter look ([#259](https://github.com/alex-yanchenko/skaldr/issues/259)) ([d6bc1f6](https://github.com/alex-yanchenko/skaldr/commit/d6bc1f6320565ad87275434f567d27fbf0ec49d0))
* **render:** refresh the page with colour, scroll-driven motion, a contents panel and opt-in numbered sections ([#256](https://github.com/alex-yanchenko/skaldr/issues/256)) ([1ecb132](https://github.com/alex-yanchenko/skaldr/commit/1ecb132c91a4c4e855bd2d00edf4ef1748d8c2ba))

## [4.2.0](https://github.com/alex-yanchenko/skaldr/compare/v4.1.0...v4.2.0) (2026-10-26)


### Features

* **export:** colour github mermaid charts, fold collapsed sections and alert toned grid cells ([#235](https://github.com/alex-yanchenko/skaldr/issues/235)) ([c8081bb](https://github.com/alex-yanchenko/skaldr/commit/c8081bbb863af92ef0c94c191cabb0e8e8f614a0))
* **export:** write a data: image as a sibling file in the github export ([#251](https://github.com/alex-yanchenko/skaldr/issues/251)) ([5e44bd2](https://github.com/alex-yanchenko/skaldr/commit/5e44bd241a4f0b17c532b317e29b9bf4502fff15))
* **notion:** create pages from a template page so they keep its page settings ([#244](https://github.com/alex-yanchenko/skaldr/issues/244)) ([6ba4753](https://github.com/alex-yanchenko/skaldr/commit/6ba4753225e93b1b257b023e3caf84a19f8456f4))
* **publish:** carry the icon and cover to jira and slack, and write adf fields and references natively ([#248](https://github.com/alex-yanchenko/skaldr/issues/248)) ([a6943d6](https://github.com/alex-yanchenko/skaldr/commit/a6943d67f0f1495e2be95c550a7df22e30c2981f))
* **publish:** make split sections notion database rows with their fields as properties (opt in) ([#252](https://github.com/alex-yanchenko/skaldr/issues/252)) ([d5b5bba](https://github.com/alex-yanchenko/skaldr/commit/d5b5bba29a5271595934f610de1e75f0085cc26e))


### Bug Fixes

* **auth:** read each keychain item once per command and only the sign-in a target names ([#245](https://github.com/alex-yanchenko/skaldr/issues/245)) ([e745d89](https://github.com/alex-yanchenko/skaldr/commit/e745d8915b5d57e48b658bfb6d7d0ef4272e2d5f))
* **cli:** locate unfilled placeholders under --check --strict and never half-write a new starter ([#239](https://github.com/alex-yanchenko/skaldr/issues/239)) ([9b72ff3](https://github.com/alex-yanchenko/skaldr/commit/9b72ff31e124bce538d78af2e4a52645ea91440d))
* **export:** colour diagram nodes from the page stylesheet and state when an archive rechecks edits ([#240](https://github.com/alex-yanchenko/skaldr/issues/240)) ([7a8ac90](https://github.com/alex-yanchenko/skaldr/commit/7a8ac901d52aab7d66eb74f4116ab55680e514d2))
* **export:** keep code text from breaking the notion page ([#243](https://github.com/alex-yanchenko/skaldr/issues/243)) ([b2bac97](https://github.com/alex-yanchenko/skaldr/commit/b2bac97ab8a3d95899ad6cbad153955123771b40))
* **export:** keep notion heading levels apart by moving a page's headings up one level when one would be deeper than heading 4 ([#250](https://github.com/alex-yanchenko/skaldr/issues/250)) ([4839262](https://github.com/alex-yanchenko/skaldr/commit/4839262de5f7b27a0e7709ba632e1fbce9a245b3))
* **matrix:** show a cell's badge name beside its label in every target ([#246](https://github.com/alex-yanchenko/skaldr/issues/246)) ([7606f5d](https://github.com/alex-yanchenko/skaldr/commit/7606f5dbc552e696d7f5535034de73c03c3a2066))
* **notion:** split requests under the sizes Notion accepts and name a 413 ([#241](https://github.com/alex-yanchenko/skaldr/issues/241)) ([ba75d05](https://github.com/alex-yanchenko/skaldr/commit/ba75d05803c935a5811865a8a0fd2cda36b002c1))
* **publish:** report a revoked jira token as a sign-in problem and keep unknown notion people as names ([#247](https://github.com/alex-yanchenko/skaldr/issues/247)) ([f9923c2](https://github.com/alex-yanchenko/skaldr/commit/f9923c2c8fc65fbed98616da81c08d2357e68305))
* **publish:** send untouched slack canvas sections as skaldr wrote them ([#242](https://github.com/alex-yanchenko/skaldr/issues/242)) ([b2deaf4](https://github.com/alex-yanchenko/skaldr/commit/b2deaf40573f91e72607d35d644174019ba14dd3))


### Code Refactoring

* split models, compute and the largest test files by responsibility ([#253](https://github.com/alex-yanchenko/skaldr/issues/253)) ([90b3a83](https://github.com/alex-yanchenko/skaldr/commit/90b3a83a520ffe90b64676cf05ecda21ebf9ef28))

## [4.1.0](https://github.com/alex-yanchenko/skaldr/compare/v4.0.1...v4.1.0) (2026-10-17)


### Features

* **cli:** add outline and show to read one region of a content file word for word ([#234](https://github.com/alex-yanchenko/skaldr/issues/234)) ([6c86efb](https://github.com/alex-yanchenko/skaldr/commit/6c86efbc1a0e30934529b90ca8c6fdc7eaf2f7e9))
* **export:** write a slack link card as its bare url and keep an emoji shortcode as text ([#231](https://github.com/alex-yanchenko/skaldr/issues/231)) ([122929b](https://github.com/alex-yanchenko/skaldr/commit/122929b6c764dc1c273f7469090971cb0216725b))
* **export:** write blocks as jira's native forms in the adf export ([#224](https://github.com/alex-yanchenko/skaldr/issues/224)) ([7deadfe](https://github.com/alex-yanchenko/skaldr/commit/7deadfee2dfeac5b9b9c73f4ddfee0974f949236))
* **export:** write blocks in the forms github renders natively ([#230](https://github.com/alex-yanchenko/skaldr/issues/230)) ([372c4bb](https://github.com/alex-yanchenko/skaldr/commit/372c4bb0726f36dbfbffb7c93877489e5e27034a))
* **export:** write fact strips, cards, key-value lists, definitions and quote lists natively for notion ([#223](https://github.com/alex-yanchenko/skaldr/issues/223)) ([38c46f0](https://github.com/alex-yanchenko/skaldr/commit/38c46f06d60b3dd2d474d19f94f30958d5cea04e))
* **export:** write fact strips, definitions, cards and cell lists in canvas forms on slack ([#225](https://github.com/alex-yanchenko/skaldr/issues/225)) ([53abdfd](https://github.com/alex-yanchenko/skaldr/commit/53abdfdf298a9a5a1c14af56716ab7c7aea58511))
* **export:** write highlights, decision lists and column widths to adf ([#233](https://github.com/alex-yanchenko/skaldr/issues/233)) ([6f38b6f](https://github.com/alex-yanchenko/skaldr/commit/6f38b6ff9c910d96db50bd3b096f4d229881e6ae))
* **export:** write tabs and multi-case requests as native notion tabs ([#232](https://github.com/alex-yanchenko/skaldr/issues/232)) ([71266b3](https://github.com/alex-yanchenko/skaldr/commit/71266b397c33fcf69dcd67fdb3f02b2fbc074885))
* **publish:** write a split section's fields to its jira issue when the target asks for it ([#227](https://github.com/alex-yanchenko/skaldr/issues/227)) ([24a207a](https://github.com/alex-yanchenko/skaldr/commit/24a207a079eb04982edfd53e8dc8e22340c3818b))


### Bug Fixes

* **export:** write a slack canvas nested list in its parent's kind and compare it as slack stores it ([#222](https://github.com/alex-yanchenko/skaldr/issues/222)) ([a4ed84f](https://github.com/alex-yanchenko/skaldr/commit/a4ed84fc059e95214e8e19afbb30afac0b614451))
* **models:** refuse index parts outside the index folder, an empty index intro and a negative estimate ([#226](https://github.com/alex-yanchenko/skaldr/issues/226)) ([79ed57d](https://github.com/alex-yanchenko/skaldr/commit/79ed57df2098c456604c72f894bdb6cd38b7b345))
* **render:** write the pdf through the file replace, read scripts beside operators as prose and budget highlighting ([#228](https://github.com/alex-yanchenko/skaldr/issues/228)) ([d334b3a](https://github.com/alex-yanchenko/skaldr/commit/d334b3a58bef69bb3112ba177bd7e1decc5674fa))

## [4.0.1](https://github.com/alex-yanchenko/skaldr/compare/v4.0.0...v4.0.1) (2026-10-15)


### Bug Fixes

* **publish:** write a slack canvas with one whole-body replace and dates as text ([#220](https://github.com/alex-yanchenko/skaldr/issues/220)) ([5be2769](https://github.com/alex-yanchenko/skaldr/commit/5be27696d002f439b76694a4caa81779ecb4a2e8))

## [4.0.0](https://github.com/alex-yanchenko/skaldr/compare/v3.3.0...v4.0.0) (2026-10-15)


### ⚠ BREAKING CHANGES

* **export:** `--export`, `--check --for` and `publish` now refuse, naming the YAML path and what to write instead: `--export markdown` a document holding a colour span; `--export notion` one holding a span with both a colour and a highlight, a same-page `#anchor` link, or a `doc:` link to another document; `--export adf` one holding a same-page `#anchor` link; `--export slack` one holding a colour span, a highlight span, an underline, a same-page `#anchor` link or a `doc:` link. Write the text without the mark, the heading's name without the link, or an https link to the other document.
* **export:** a document holding a `range` block, at any depth, now fails `--export markdown`, `--export notion`, `--export adf`, `--export slack`, `skaldr publish` and `skaldr --check --for <target>` with an error naming the block's path; write a `meter` or a `table` in its place in a document you export.
* **export:** `--export slack` and `--check --for slack` now fail on a panel holding a table, callout, note, toggle, tabs, image or divider, on a grid of four or more cells, a toned grid cell, a grid cell holding a table, callout, note or divider, and a grid inside a grid cell; move the block out of the panel or grid, split the grid, or drop the cell's tone. `--export adf` and a publish to Jira now fail on a table inside a grid cell and on a divider inside a walkthrough step; move the block out of the grid or the step.

### Features

* **blocks:** name an image by URL and add a media block ([#197](https://github.com/alex-yanchenko/skaldr/issues/197)) ([9842a2b](https://github.com/alex-yanchenko/skaldr/commit/9842a2b29a697f6484c2a42636e86b41a26b696a))
* **cli:** look up one block or section with skaldr --guide &lt;name&gt; ([#190](https://github.com/alex-yanchenko/skaldr/issues/190)) ([bcfd281](https://github.com/alex-yanchenko/skaldr/commit/bcfd281d555f20a74a28f6fb3722213d5f3675b5))
* **export:** keep a table whole when --chunk splits a notion page ([#191](https://github.com/alex-yanchenko/skaldr/issues/191)) ([6576db6](https://github.com/alex-yanchenko/skaldr/commit/6576db60e1995c529fb2e03db65a6d88826b46af))
* **export:** refuse callout and grid content a target cannot show and write tabs as toggles on notion and jira ([#212](https://github.com/alex-yanchenko/skaldr/issues/212)) ([0cf6186](https://github.com/alex-yanchenko/skaldr/commit/0cf6186bae694a19cd6a73684194b89563c5c958))
* **export:** refuse diagrams, ranges and data: images a target cannot show and write charts and math in a form it can ([#213](https://github.com/alex-yanchenko/skaldr/issues/213)) ([0d7d9c9](https://github.com/alex-yanchenko/skaldr/commit/0d7d9c94ff758a9c1c29abbf7fc9c557d5b9a7c1))
* **export:** refuse inline marks, links and list forms a target cannot show ([#214](https://github.com/alex-yanchenko/skaldr/issues/214)) ([e71df75](https://github.com/alex-yanchenko/skaldr/commit/e71df75346ed2049a79a20f50725f34e0ec699d1))
* **export:** show tones as dots on github and slack ([#217](https://github.com/alex-yanchenko/skaldr/issues/217)) ([752f5df](https://github.com/alex-yanchenko/skaldr/commit/752f5dfc9b2ab6f5713a1b32000de38af93891ca))
* **export:** write a date chip's label and its date in every target ([#216](https://github.com/alex-yanchenko/skaldr/issues/216)) ([1a5439d](https://github.com/alex-yanchenko/skaldr/commit/1a5439d2631f6c6ac1f2a5fd64d36a6194a33940))
* **export:** write a document as adf for jira with --export adf ([#198](https://github.com/alex-yanchenko/skaldr/issues/198)) ([031932c](https://github.com/alex-yanchenko/skaldr/commit/031932cb58717b3646a88340a58b18883e3b7dbc))
* **export:** write a document as slack canvas markdown with --export slack ([#208](https://github.com/alex-yanchenko/skaldr/issues/208)) ([e34efc1](https://github.com/alex-yanchenko/skaldr/commit/e34efc180bd59325f4d90b0cb049bf8b6ec24abe))
* **link:** add a link block and a page icon and cover ([#194](https://github.com/alex-yanchenko/skaldr/issues/194)) ([d256d64](https://github.com/alex-yanchenko/skaldr/commit/d256d64f41df90aee4d5099e43144406497a40df))
* **people:** a slack member id on people and canvas mentions ([#215](https://github.com/alex-yanchenko/skaldr/issues/215)) ([3803c85](https://github.com/alex-yanchenko/skaldr/commit/3803c85bad47a09eb338d3567ba260ddb69d69c8))
* **plan:** ship a working plan starter with skaldr new plan and --guide plan ([#200](https://github.com/alex-yanchenko/skaldr/issues/200)) ([f316360](https://github.com/alex-yanchenko/skaldr/commit/f316360e6e89511d000f8a4b6a30cfaa634bb7d4))
* **publish:** link each notion page and jira issue that hold the same part of a document ([#211](https://github.com/alex-yanchenko/skaldr/issues/211)) ([1ddcf0e](https://github.com/alex-yanchenko/skaldr/commit/1ddcf0ebb00c309aa07d4e091d0e12487473b4a8))
* **publish:** plan and apply a publish with a state file, remote-edit checks and a transport contract ([#199](https://github.com/alex-yanchenko/skaldr/issues/199)) ([af48bf7](https://github.com/alex-yanchenko/skaldr/commit/af48bf7958bf4a5baab27bd44f38b8735cf635ea))
* **publish:** publish a document to slack canvases signed in with your own user token ([#218](https://github.com/alex-yanchenko/skaldr/issues/218)) ([b6207cf](https://github.com/alex-yanchenko/skaldr/commit/b6207cf981ba780783e8fb2e4c62a08645444b0a))
* **publish:** publish to jira cloud with a jira transport, client and sign-in ([#202](https://github.com/alex-yanchenko/skaldr/issues/202)) ([77510b5](https://github.com/alex-yanchenko/skaldr/commit/77510b5abc9d5558ccd21be3cb856cedbfee3621))
* **publish:** publish to notion with a notion transport, client and token renewal ([#203](https://github.com/alex-yanchenko/skaldr/issues/203)) ([0c72253](https://github.com/alex-yanchenko/skaldr/commit/0c7225303000f0473a59a777084e7296506cd6f2))
* **request:** let a case fill several declared variables through values ([#192](https://github.com/alex-yanchenko/skaldr/issues/192)) ([aee0890](https://github.com/alex-yanchenko/skaldr/commit/aee0890d30a473cb7bdf9bb0d556a87a02de4fc2))
* **request:** record a database, SQL or MCP query as evidence ([#193](https://github.com/alex-yanchenko/skaldr/issues/193)) ([c6cf20d](https://github.com/alex-yanchenko/skaldr/commit/c6cf20d5fbd5e6956ddbadf625199f5bbbff9697))
* **richtext:** add typed links for dates, people, issues and documents ([#196](https://github.com/alex-yanchenko/skaldr/issues/196)) ([a301313](https://github.com/alex-yanchenko/skaldr/commit/a301313cf9c63f7f07c6d532bdff68f7cc45c47b))
* **section:** show issue fields as a fact strip on a section ([#195](https://github.com/alex-yanchenko/skaldr/issues/195)) ([7401e65](https://github.com/alex-yanchenko/skaldr/commit/7401e6531826ec6928c1f49068c0fae3b9715417))


### Bug Fixes

* **adf:** drop the table of contents and name the author's block and path in refusals ([#206](https://github.com/alex-yanchenko/skaldr/issues/206)) ([4c8e352](https://github.com/alex-yanchenko/skaldr/commit/4c8e352b95d08832f7ba74ef316b37210562899c))
* **auth:** close keychain crash windows and let every sign-in be named and removed ([#207](https://github.com/alex-yanchenko/skaldr/issues/207)) ([c28dbe3](https://github.com/alex-yanchenko/skaldr/commit/c28dbe3bf2bd233fc047436808e83bd2fb079cdc))
* **auth:** keep one sign-in per jira site and per notion workspace ([#185](https://github.com/alex-yanchenko/skaldr/issues/185)) ([83e4c5b](https://github.com/alex-yanchenko/skaldr/commit/83e4c5bdf2f788f45bb50e1af7cb5df13bf1d510))
* **export:** show blocked and panels as the page does and keep slack lists apart ([#209](https://github.com/alex-yanchenko/skaldr/issues/209)) ([df431fa](https://github.com/alex-yanchenko/skaldr/commit/df431fa27c7f60fec49d25be09d96b04d4c82849))
* **publish:** compare a saved copy in the transport's current form ([#205](https://github.com/alex-yanchenko/skaldr/issues/205)) ([41f247f](https://github.com/alex-yanchenko/skaldr/commit/41f247fd77349108be9850ca3dfe8bcfdba69b93))
* **render:** remember the reader's page width across reloads like the theme ([#201](https://github.com/alex-yanchenko/skaldr/issues/201)) ([a0471d4](https://github.com/alex-yanchenko/skaldr/commit/a0471d42df6d04836c74af411ad6aed6479adb55))


### Code Refactoring

* **export:** lower each top-level block into its own region ([#186](https://github.com/alex-yanchenko/skaldr/issues/186)) ([7d76d13](https://github.com/alex-yanchenko/skaldr/commit/7d76d13b930bbf1a3ef3f839e645ac1487f321f1))
* **export:** make the run writers generic and parse table rows once into typed rows ([#187](https://github.com/alex-yanchenko/skaldr/issues/187)) ([e31ece8](https://github.com/alex-yanchenko/skaldr/commit/e31ece8fb01b431788f75834ae310fc332822d7b))
* **export:** name each block in the export tree and fold it in every writer ([#219](https://github.com/alex-yanchenko/skaldr/issues/219)) ([fd4ad43](https://github.com/alex-yanchenko/skaldr/commit/fd4ad43f4485d4d8413b989182d7e0f943d7211c))
* **export:** refuse what a target cannot show from one capability table ([#210](https://github.com/alex-yanchenko/skaldr/issues/210)) ([00c66cc](https://github.com/alex-yanchenko/skaldr/commit/00c66cc0714d56a6a85d719fb34a636512bd0179))

## [3.3.0](https://github.com/alex-yanchenko/skaldr/compare/v3.2.1...v3.3.0) (2026-10-06)


### Features

* **index:** build one page from several documents with an index ([#178](https://github.com/alex-yanchenko/skaldr/issues/178)) ([46bb5e4](https://github.com/alex-yanchenko/skaldr/commit/46bb5e4de8a1f06c93d69f726cea9a7536c8fc66))
* **render:** highlight code blocks in the html page with pygments ([#182](https://github.com/alex-yanchenko/skaldr/issues/182)) ([9068938](https://github.com/alex-yanchenko/skaldr/commit/90689380b0bdec72133f2d8a704e775376d9d597))


### Bug Fixes

* **export-markdown:** keep lists apart across containers and write emphasis github can read ([#184](https://github.com/alex-yanchenko/skaldr/issues/184)) ([0c1d132](https://github.com/alex-yanchenko/skaldr/commit/0c1d13291be63c2128cfa286aae122a7ee4219d7))
* **release:** install and test the regenerated formula with brew before pushing it ([#181](https://github.com/alex-yanchenko/skaldr/issues/181)) ([a3d6d3c](https://github.com/alex-yanchenko/skaldr/commit/a3d6d3cb221d797dd0dc6bab48dffda3850862b3))


### Code Refactoring

* **publish:** compare parsed sources with yaml.dump instead of a hand-written walk ([#180](https://github.com/alex-yanchenko/skaldr/issues/180)) ([00d96c4](https://github.com/alex-yanchenko/skaldr/commit/00d96c41d7cc5c08e31267b8eaeec591c7010b1b))
* **publish:** move the publish block schema out of the publish package and add a connector seam ([#183](https://github.com/alex-yanchenko/skaldr/issues/183)) ([ba21419](https://github.com/alex-yanchenko/skaldr/commit/ba21419ac4f3be17cc76bb361bb469a5865e820e))

## [3.2.1](https://github.com/alex-yanchenko/skaldr/compare/v3.2.0...v3.2.1) (2026-10-05)


### Bug Fixes

* **auth:** say what skaldr waits for when the keychain is slow, and stop after two minutes ([#176](https://github.com/alex-yanchenko/skaldr/issues/176)) ([aea1900](https://github.com/alex-yanchenko/skaldr/commit/aea19001dabfd801e9441371ad0fcac6e65f47df))
* **export-notion:** show each status colour once, in distinct colours, and size tables for a full-width page ([#172](https://github.com/alex-yanchenko/skaldr/issues/172)) ([caed4d4](https://github.com/alex-yanchenko/skaldr/commit/caed4d4ed2ae8b85e3aa318f41d792b31d78db70))
* **export-notion:** split a section and a table that are longer than --chunk ([#177](https://github.com/alex-yanchenko/skaldr/issues/177)) ([5ce9a12](https://github.com/alex-yanchenko/skaldr/commit/5ce9a127fa26406b8b9f2c79092182a8d7f7bfdb))
* **models:** a labelled badge column is a column, code names its language, an unset swimlane state shows none, and meta.source is rich text ([#175](https://github.com/alex-yanchenko/skaldr/issues/175)) ([48b2df9](https://github.com/alex-yanchenko/skaldr/commit/48b2df9567cc797180da4fbabd934c7661775cfd))
* **richtext:** read list lines in prose bodies as lists ([#173](https://github.com/alex-yanchenko/skaldr/issues/173)) ([41d4a37](https://github.com/alex-yanchenko/skaldr/commit/41d4a377ddb210b666fb3a7593998b5c8fcb1b78))

## [3.2.0](https://github.com/alex-yanchenko/skaldr/compare/v3.1.0...v3.2.0) (2026-10-05)


### Features

* **auth:** sign in to notion with oauth and jira with an api token ([#150](https://github.com/alex-yanchenko/skaldr/issues/150)) ([ac1515d](https://github.com/alex-yanchenko/skaldr/commit/ac1515d6a4d22931dd123fb56f38bad24733185b))
* **blocks:** add divider, level 4 heading, toggle and tabs blocks ([#162](https://github.com/alex-yanchenko/skaldr/issues/162)) ([57217a2](https://github.com/alex-yanchenko/skaldr/commit/57217a2e0768f11c523d5a80a965d663b685acc7))
* **blocks:** list numbering and decisions, callout icons, and toned table columns ([#161](https://github.com/alex-yanchenko/skaldr/issues/161)) ([b82fa34](https://github.com/alex-yanchenko/skaldr/commit/b82fa34e8f650bbb51f9bc5527dfbdecedbb4548))
* **export:** export badges, states and measures in both Markdown flavors ([#156](https://github.com/alex-yanchenko/skaldr/issues/156)) ([6648708](https://github.com/alex-yanchenko/skaldr/commit/6648708e7d12a75ded6db9519d127ce132e3869c))
* **export:** export Notion-flavored Markdown with --export notion and split it with --chunk ([#155](https://github.com/alex-yanchenko/skaldr/issues/155)) ([2cc40bc](https://github.com/alex-yanchenko/skaldr/commit/2cc40bc1642ce6a2943f42ccf5ef0abbe2b1460e))
* **export:** export requests and diagrams, so every block has a Markdown form ([#158](https://github.com/alex-yanchenko/skaldr/issues/158)) ([15fd454](https://github.com/alex-yanchenko/skaldr/commit/15fd4545e4473431b12dc5803fce9427ea33f648))
* **export:** export text blocks as GitHub-flavored Markdown with --export markdown ([#154](https://github.com/alex-yanchenko/skaldr/issues/154)) ([c1e8914](https://github.com/alex-yanchenko/skaldr/commit/c1e8914ea02019111f17be2e3480eb9be4dafbd2))
* **publish:** add a publish block naming where a document publishes ([#149](https://github.com/alex-yanchenko/skaldr/issues/149)) ([ddaa736](https://github.com/alex-yanchenko/skaldr/commit/ddaa736a0cedb16ffe2cd03ffc7f944ff8b8d452))
* **richtext:** underline, sub and superscript, coloured spans and MathML math ([#163](https://github.com/alex-yanchenko/skaldr/issues/163)) ([79636e4](https://github.com/alex-yanchenko/skaldr/commit/79636e47d9e03198e8f8d393f1a01c363d737655))


### Bug Fixes

* **auth:** refuse a jira site off atlassian.net, a stateless oauth callback and insecure keyrings, and keep secrets out of error chains ([#165](https://github.com/alex-yanchenko/skaldr/issues/165)) ([de009b5](https://github.com/alex-yanchenko/skaldr/commit/de009b5caeac1728eaa02adfd8c62e0a3f5a3690))
* **cli:** keep a live page live under --if-stale, write every file through one safe writer, and refuse ignored flags ([#170](https://github.com/alex-yanchenko/skaldr/issues/170)) ([a36f286](https://github.com/alex-yanchenko/skaldr/commit/a36f286ba44bcb7753546bbb3c32edfb6d8f47da))
* **export:** make the notion export read back as written, and cap github list markers at nine digits ([#169](https://github.com/alex-yanchenko/skaldr/issues/169)) ([b71e73e](https://github.com/alex-yanchenko/skaldr/commit/b71e73e26a7c14ce324c6b9701d3513e5d8aa7ce))
* **export:** refuse to overwrite files an export did not write, and show one donut total everywhere ([#171](https://github.com/alex-yanchenko/skaldr/issues/171)) ([a5d0f4d](https://github.com/alex-yanchenko/skaldr/commit/a5d0f4de59a44c011bd72ea7228a41f4198ac14a))
* **mathml:** refuse unknown commands, elements and colours, and check colours with tinycss2 ([#168](https://github.com/alex-yanchenko/skaldr/issues/168)) ([7b6938f](https://github.com/alex-yanchenko/skaldr/commit/7b6938f5a40589b52d1de224fb3cb5b7c8dedfe6))
* **models:** refuse a table rollup over a badge column whose cells hold several badges ([#159](https://github.com/alex-yanchenko/skaldr/issues/159)) ([78e33c2](https://github.com/alex-yanchenko/skaldr/commit/78e33c2635f5baf8bb761cd9a4b500391f6676a0))
* **models:** trim a table cell's badge keys before checking they are declared ([#160](https://github.com/alex-yanchenko/skaldr/issues/160)) ([842b5d7](https://github.com/alex-yanchenko/skaldr/commit/842b5d721362846141998c213090ca6c4271fae2))
* **models:** validate strictly, name the path of every build error, and publish a schema that agrees with the build ([#167](https://github.com/alex-yanchenko/skaldr/issues/167)) ([8946f95](https://github.com/alex-yanchenko/skaldr/commit/8946f95fcbd3ad090c5971ba51dc86898673a4fb))


### Code Refactoring

* **publish:** drop on_remote_edit; overwriting a remote edit is a per-run choice ([#152](https://github.com/alex-yanchenko/skaldr/issues/152)) ([451d0c9](https://github.com/alex-yanchenko/skaldr/commit/451d0c9a2ce40b9eeb1cfb731bdc4cea8216b956))
* **richtext:** parse inline rich text into runs that every writer shares ([#153](https://github.com/alex-yanchenko/skaldr/issues/153)) ([3e0ab0a](https://github.com/alex-yanchenko/skaldr/commit/3e0ab0a10a683d303ed3dad85569ad0d7392a568))
* **richtext:** parse rich text with markdown-it-py and name the field every rich-text error sits in ([#166](https://github.com/alex-yanchenko/skaldr/issues/166)) ([8154839](https://github.com/alex-yanchenko/skaldr/commit/81548393a1b88ab1f6713e56610bf5e46199784f))

## [3.1.0](https://github.com/alex-yanchenko/skaldr/compare/v3.0.1...v3.1.0) (2026-09-25)


### Features

* **request:** run an exact command in place of the composed curl ([#144](https://github.com/alex-yanchenko/skaldr/issues/144)) ([1b02500](https://github.com/alex-yanchenko/skaldr/commit/1b025006d067f9e486bb0b07aff75f90dded3a2c))

## [3.0.1](https://github.com/alex-yanchenko/skaldr/compare/v3.0.0...v3.0.1) (2026-09-25)


### Bug Fixes

* **cli:** keep --no-source under --watch, and say an --embed fragment carries its source ([#145](https://github.com/alex-yanchenko/skaldr/issues/145)) ([ec48b37](https://github.com/alex-yanchenko/skaldr/commit/ec48b3752253fc107bfa8498f7a78592ef25d209))

## [3.0.0](https://github.com/alex-yanchenko/skaldr/compare/v2.12.1...v3.0.0) (2026-09-16)


### ⚠ BREAKING CHANGES

* **request_flow:** request_flow no longer renders a combined script or a "Copy the whole script" button, and secret_style is no longer a field on request or request_flow. A document setting it fails to parse.

### Features

* **request_flow:** drop the combined script and secret_style, and choose a case with CSS ([#142](https://github.com/alex-yanchenko/skaldr/issues/142)) ([33218f1](https://github.com/alex-yanchenko/skaldr/commit/33218f1a0f50d743f5a67ad9d0257790a8365c57))

## [2.12.1](https://github.com/alex-yanchenko/skaldr/compare/v2.12.0...v2.12.1) (2026-09-16)


### Bug Fixes

* **request:** tab scoping, script sync, header name rules, and a check that gates a render ([#140](https://github.com/alex-yanchenko/skaldr/issues/140)) ([9142465](https://github.com/alex-yanchenko/skaldr/commit/91424652d5e742be94614f5c3f455d16a286d349))

## [2.12.0](https://github.com/alex-yanchenko/skaldr/compare/v2.11.2...v2.12.0) (2026-09-15)


### Features

* **request_flow:** chain several calls, passing a captured value between them ([#138](https://github.com/alex-yanchenko/skaldr/issues/138)) ([8b289d2](https://github.com/alex-yanchenko/skaldr/commit/8b289d245506a497708f92b85fa98a4750e2d4c6))
* **request:** a request block that records an HTTP call the reader can re-run ([#136](https://github.com/alex-yanchenko/skaldr/issues/136)) ([abe6cdf](https://github.com/alex-yanchenko/skaldr/commit/abe6cdf95f90fd99d5e56f394429c075902a0f53))
* **request:** keep a reader's non-secret fields, and offer to name a secret ([#139](https://github.com/alex-yanchenko/skaldr/issues/139)) ([9aaf877](https://github.com/alex-yanchenko/skaldr/commit/9aaf877cbec04594acc7341bb7c7429c04469eb3))

## [2.11.2](https://github.com/alex-yanchenko/skaldr/compare/v2.11.1...v2.11.2) (2026-09-11)


### Bug Fixes

* **render:** stop authored content from ending the embedded source block ([#134](https://github.com/alex-yanchenko/skaldr/issues/134)) ([af26a16](https://github.com/alex-yanchenko/skaldr/commit/af26a169dff1afd06b0df6bc27461d4287758835))

## [2.11.1](https://github.com/alex-yanchenko/skaldr/compare/v2.11.0...v2.11.1) (2026-08-20)


### Miscellaneous Chores

* **release:** force 2.11.1 so the corrected skill text reaches users ([#132](https://github.com/alex-yanchenko/skaldr/issues/132)) ([cb99904](https://github.com/alex-yanchenko/skaldr/commit/cb99904b810c830da82f285d1c27e059cf276b25))

## [2.11.0](https://github.com/alex-yanchenko/skaldr/compare/v2.10.0...v2.11.0) (2026-08-17)


### Features

* **cli:** keep a page live without a watcher process (--live, --if-stale) ([#128](https://github.com/alex-yanchenko/skaldr/issues/128)) ([9601c0d](https://github.com/alex-yanchenko/skaldr/commit/9601c0d5906518b7ff7c16ccd918a3ac09dd55d5))

## [2.10.0](https://github.com/alex-yanchenko/skaldr/compare/v2.9.0...v2.10.0) (2026-08-14)


### Features

* **swimlane:** align number badges to a uniform width ([#125](https://github.com/alex-yanchenko/skaldr/issues/125)) ([56bf69e](https://github.com/alex-yanchenko/skaldr/commit/56bf69e6c041a49eca97cc053d2cebd6a145376e))


### Bug Fixes

* **swimlane:** right-align the number in the badge (tabular) ([#127](https://github.com/alex-yanchenko/skaldr/issues/127)) ([3e12d8a](https://github.com/alex-yanchenko/skaldr/commit/3e12d8a8bb5bbee256a2c7462594729aad5f1d9d))

## [2.9.0](https://github.com/alex-yanchenko/skaldr/compare/v2.8.0...v2.9.0) (2026-08-13)


### Features

* **swimlane:** auto-render a state legend under the grid ([#123](https://github.com/alex-yanchenko/skaldr/issues/123)) ([87c9fd7](https://github.com/alex-yanchenko/skaldr/commit/87c9fd7a9f476c1fe56c32d1b0a34cd8bac9ce84))

## [2.8.0](https://github.com/alex-yanchenko/skaldr/compare/v2.7.0...v2.8.0) (2026-08-11)


### Features

* **swimlane:** replace emphasis state with a 5-state progress axis ([#122](https://github.com/alex-yanchenko/skaldr/issues/122)) ([a77c7c4](https://github.com/alex-yanchenko/skaldr/commit/a77c7c4348316d6ca2baf4493851b657cbf60eb6))


### Bug Fixes

* **nightly:** use pip-audit --disable-pip to avoid the ensurepip venv crash ([#120](https://github.com/alex-yanchenko/skaldr/issues/120)) ([ffe1d19](https://github.com/alex-yanchenko/skaldr/commit/ffe1d19c60fa88848edbc83bc3234bb38d883000))

## [2.7.0](https://github.com/alex-yanchenko/skaldr/compare/v2.6.0...v2.7.0) (2026-08-06)


### Features

* **cli:** self-syncing skills — refresh installed skills on run after an upgrade ([#118](https://github.com/alex-yanchenko/skaldr/issues/118)) ([823e965](https://github.com/alex-yanchenko/skaldr/commit/823e965c2e05256c5084dea2d9dcae1b3b26146f))

## [2.6.0](https://github.com/alex-yanchenko/skaldr/compare/v2.5.0...v2.6.0) (2026-08-05)


### Features

* **callout:** self-explaining tone error naming the allowed set and the offending value ([#116](https://github.com/alex-yanchenko/skaldr/issues/116)) ([5c77a21](https://github.com/alex-yanchenko/skaldr/commit/5c77a21716c5339d43ea8b8dfde71fde3e7c006a))
* **table:** default column kind to "text" — a plain column is just {key, label} ([#115](https://github.com/alex-yanchenko/skaldr/issues/115)) ([4a5df2c](https://github.com/alex-yanchenko/skaldr/commit/4a5df2cdfae411e1ca9ae45bd17a8b1b1366e09f))

## [2.5.0](https://github.com/alex-yanchenko/skaldr/compare/v2.4.0...v2.5.0) (2026-08-03)


### Features

* **cards:** of_tables — derive a drift-proof summary count across several rollup tables ([#113](https://github.com/alex-yanchenko/skaldr/issues/113)) ([d667923](https://github.com/alex-yanchenko/skaldr/commit/d66792374ac9095fb03024e475c29e5b6bbfa055))
* **cli:** add --version (reads the installed package version) ([#110](https://github.com/alex-yanchenko/skaldr/issues/110)) ([95dc1c7](https://github.com/alex-yanchenko/skaldr/commit/95dc1c7a1e5455ae1999f62f27bbde04242a3d4d))
* **placeholders:** allow - in names; hard-fail a malformed {{token}} instead of silent prose ([#112](https://github.com/alex-yanchenko/skaldr/issues/112)) ([0645841](https://github.com/alex-yanchenko/skaldr/commit/064584168fd0c08e7380106c4f1686e6abaaa6a7))
* **walkthrough:** default a quiet rail on every step — tone only recolours it ([#111](https://github.com/alex-yanchenko/skaldr/issues/111)) ([a5262e1](https://github.com/alex-yanchenko/skaldr/commit/a5262e1e15950f70433a5133ad4eb3afd490eb9e))

## [2.4.0](https://github.com/alex-yanchenko/skaldr/compare/v2.3.0...v2.4.0) (2026-07-31)


### Features

* **cards:** matrix-derived counts — drift-proof summary cards ([#108](https://github.com/alex-yanchenko/skaldr/issues/108)) ([bdbfd86](https://github.com/alex-yanchenko/skaldr/commit/bdbfd860228b95a88ed54bafec6f07854f924092))
* **heading:** optional sub caption + uniform blank-sub guard; quick wins (pct_of_total docs, footnote comment) ([#105](https://github.com/alex-yanchenko/skaldr/issues/105)) ([0b3bc22](https://github.com/alex-yanchenko/skaldr/commit/0b3bc22aa0f9e9737c3e9f38f29f7c8f82bcfba3))
* **matrix:** coverage/RACI grid block — rows, columns, one state per cell ([#107](https://github.com/alex-yanchenko/skaldr/issues/107)) ([a16cfcd](https://github.com/alex-yanchenko/skaldr/commit/a16cfcd0ff07a8b4262ef4702386bb8961293c6f))
* **render:** embed the YAML source in every render + skaldr --extract-source to recover it ([#103](https://github.com/alex-yanchenko/skaldr/issues/103)) ([963a0f3](https://github.com/alex-yanchenko/skaldr/commit/963a0f3780ee94d4f8235891599ba9ddc3fe7a42))
* **skills:** add skaldr-reflect — ranked pain-points report for the maintainer ([#109](https://github.com/alex-yanchenko/skaldr/issues/109)) ([c11212e](https://github.com/alex-yanchenko/skaldr/commit/c11212eabf1a11abc4f9049e9e7189214ee9f81a))
* **table:** tint_by — faint per-row heatmap keyed to a badge column ([#106](https://github.com/alex-yanchenko/skaldr/issues/106)) ([758ae89](https://github.com/alex-yanchenko/skaldr/commit/758ae89575149dc9153bdf53267b00e280bbce65))

## [2.3.0](https://github.com/alex-yanchenko/skaldr/compare/v2.2.1...v2.3.0) (2026-07-27)


### Features

* **skills:** add a skills/ library + a presentation-builder skill; --install-skill installs all ([#100](https://github.com/alex-yanchenko/skaldr/issues/100)) ([93388e2](https://github.com/alex-yanchenko/skaldr/commit/93388e288cf91d23fe3361d9ab1421c3daf2cd5a))

## [2.2.1](https://github.com/alex-yanchenko/skaldr/compare/v2.2.0...v2.2.1) (2026-07-24)


### Bug Fixes

* **deflist:** undefined --s5 zeroed the term/body gap; guard with a css-var-defined test ([#98](https://github.com/alex-yanchenko/skaldr/issues/98)) ([091151b](https://github.com/alex-yanchenko/skaldr/commit/091151b9e47bb2c4aa359212f1c488f7167d6dbb))

## [2.2.0](https://github.com/alex-yanchenko/skaldr/compare/v2.1.0...v2.2.0) (2026-07-24)


### Features

* {{placeholder}} blanks + --check --strict gate ([#96](https://github.com/alex-yanchenko/skaldr/issues/96)) ([43d4a58](https://github.com/alex-yanchenko/skaldr/commit/43d4a5836e6c186899be40aa82537c4ad4578b52))
* **blocks:** def_list, note, checkbox lists ([#93](https://github.com/alex-yanchenko/skaldr/issues/93)) ([fd70044](https://github.com/alex-yanchenko/skaldr/commit/fd70044886298a510c2e370724066c40a4b821b6))
* **blocks:** panel, legend:false, 2-column walkthrough steps ([#95](https://github.com/alex-yanchenko/skaldr/issues/95)) ([29826a3](https://github.com/alex-yanchenko/skaldr/commit/29826a3810f9ec09455bc3e45399a4890cc4e323))


### Bug Fixes

* **render:** honor blank-line paragraphs in callout/quote bodies; legible walkthrough step numbers ([#92](https://github.com/alex-yanchenko/skaldr/issues/92)) ([0b5606f](https://github.com/alex-yanchenko/skaldr/commit/0b5606f563f6154b47064384701fad693d74a3fc))
* **review:** pack follow-ups — --check crash on render error, checked-style guard, .note class leak ([#97](https://github.com/alex-yanchenko/skaldr/issues/97)) ([c11b4a3](https://github.com/alex-yanchenko/skaldr/commit/c11b4a374e202502eccac7538a5af8e5df057e86))

## [2.1.0](https://github.com/alex-yanchenko/skaldr/compare/v2.0.0...v2.1.0) (2026-07-23)


### Features

* **cli:** split --install-skill and --install-plan-rule so the CLAUDE.md edit is opt-in ([#90](https://github.com/alex-yanchenko/skaldr/issues/90)) ([113ea6d](https://github.com/alex-yanchenko/skaldr/commit/113ea6d24d82b569907d3de221edc70fa28eeeaa))

## [2.0.0](https://github.com/alex-yanchenko/skaldr/compare/v1.4.0...v2.0.0) (2026-07-23)


### ⚠ BREAKING CHANGES

* **swimlane:** swimlane step `muted: bool` is removed; use `state: normal | low | blocked` instead. A report that sets `muted` on a swimlane step now fails validation.

### Features

* **anchor:** author-assignable ids on headings and sections ([#88](https://github.com/alex-yanchenko/skaldr/issues/88)) ([ed8794d](https://github.com/alex-yanchenko/skaldr/commit/ed8794d3058da854a6553a85b39d4d66d9112193))
* **cli:** --install-skill also installs a live-plan-doc rule into CLAUDE.md ([#85](https://github.com/alex-yanchenko/skaldr/issues/85)) ([db8184c](https://github.com/alex-yanchenko/skaldr/commit/db8184c127c1b89d91ac534038d87071eda588a1))
* **cli:** --watch to re-render HTML on every save ([#83](https://github.com/alex-yanchenko/skaldr/issues/83)) ([fa69eb7](https://github.com/alex-yanchenko/skaldr/commit/fa69eb7458a228e8f86e45119f63ce071f2d08fd))
* **list:** nestable list items ([#86](https://github.com/alex-yanchenko/skaldr/issues/86)) ([de26eda](https://github.com/alex-yanchenko/skaldr/commit/de26edac7567b827e38f455f2e2cb62d5915d919))
* **richtext:** same-page anchor links ([#89](https://github.com/alex-yanchenko/skaldr/issues/89)) ([cb0a16f](https://github.com/alex-yanchenko/skaldr/commit/cb0a16f7d8e414f50a384a663624097c8f6e2910))
* **swimlane:** three item states (normal/low/blocked) replacing the muted boolean ([#79](https://github.com/alex-yanchenko/skaldr/issues/79)) ([134e319](https://github.com/alex-yanchenko/skaldr/commit/134e31995670e51a1093790e456697c1275457e4))
* **table:** positional (list) rows as a compact alternative to mapping rows ([#77](https://github.com/alex-yanchenko/skaldr/issues/77)) ([2878d8e](https://github.com/alex-yanchenko/skaldr/commit/2878d8eaaab385853f66192dc0419bbf3a3c5fc1))
* **toc:** include top-level sections in the table of contents ([#81](https://github.com/alex-yanchenko/skaldr/issues/81)) ([3a44c96](https://github.com/alex-yanchenko/skaldr/commit/3a44c96b2783efb1ecfc654601522ec1a1ab0928))


### Bug Fixes

* **skill:** trim SKILL.md back under the 4KB thinness cap ([#87](https://github.com/alex-yanchenko/skaldr/issues/87)) ([3710cef](https://github.com/alex-yanchenko/skaldr/commit/3710cefe02cc6a9007299bd8077d0c50927f8b1a))
* **swimlane:** bolder solid grid lines (1.5px); dashed splits unchanged ([#76](https://github.com/alex-yanchenko/skaldr/issues/76)) ([b6a97f3](https://github.com/alex-yanchenko/skaldr/commit/b6a97f39db9808614fa7ef2b978a1271b8e1cf3b))
* **swimlane:** make column-header and group-cap text selectable ([#78](https://github.com/alex-yanchenko/skaldr/issues/78)) ([2ffd67c](https://github.com/alex-yanchenko/skaldr/commit/2ffd67c316bfdc51782f265f61942ba2aff77ac8))

## [1.4.0](https://github.com/alex-yanchenko/skaldr/compare/v1.3.3...v1.4.0) (2026-07-22)


### Features

* **cli:** --check (validate without rendering) and --emit-json (normalised model) ([#71](https://github.com/alex-yanchenko/skaldr/issues/71)) ([e2e91bb](https://github.com/alex-yanchenko/skaldr/commit/e2e91bb0d7eb5b38e3e4b04d7094287db6a5142f))
* **freshness:** per-section and document updated: stamps for living docs ([#73](https://github.com/alex-yanchenko/skaldr/issues/73)) ([1eb4640](https://github.com/alex-yanchenko/skaldr/commit/1eb46408a1706dde2895b6e3fafb00321d6e1b7b))
* **models:** !include for shared YAML fragments (relative paths, cycle detection) ([#72](https://github.com/alex-yanchenko/skaldr/issues/72)) ([bdab59d](https://github.com/alex-yanchenko/skaldr/commit/bdab59d0d68540b9d215651307033625dbd72f91))
* **swimlane:** lane/column ids + column sub-captions (string-or-object addressing) ([#69](https://github.com/alex-yanchenko/skaldr/issues/69)) ([ec2f9d6](https://github.com/alex-yanchenko/skaldr/commit/ec2f9d68232d2d0d7241e0deb56116cedf170b27))
* **swimlane:** per-step value on the ticket + totals-row refinements ([#66](https://github.com/alex-yanchenko/skaldr/issues/66)) ([1420889](https://github.com/alex-yanchenko/skaldr/commit/14208891580cc25b64e245d7e589b07a994bf5da))
* **swimlane:** step dependencies via id + depends_on, shown as a "needs N" marker ([#68](https://github.com/alex-yanchenko/skaldr/issues/68)) ([73a2f72](https://github.com/alex-yanchenko/skaldr/commit/73a2f724d6fb938d5abf7714c04fc0a1f762c9fa))
* **swimlane:** sum step values into per-column, per-lane and per-group totals ([#65](https://github.com/alex-yanchenko/skaldr/issues/65)) ([5b18ce2](https://github.com/alex-yanchenko/skaldr/commit/5b18ce27c3ed3c82a2937bf6e767c788d5216cdd))
* **table:** badge column placement:cell — chips in their own labelled column ([#70](https://github.com/alex-yanchenko/skaldr/issues/70)) ([7de24f7](https://github.com/alex-yanchenko/skaldr/commit/7de24f7843e4cfe82b1de151e0543a22e2f80ee3))
* **table:** render blank lines in rich/text cells as paragraph breaks ([#75](https://github.com/alex-yanchenko/skaldr/issues/75)) ([734d05c](https://github.com/alex-yanchenko/skaldr/commit/734d05ca3c502011e592f6bfbaa86b18175526a3))
* **table:** rollup — counts rows by a badge column into a derived summary strip ([#74](https://github.com/alex-yanchenko/skaldr/issues/74)) ([576538e](https://github.com/alex-yanchenko/skaldr/commit/576538ef461aa33aa7a0c46f52f54cc804e5e965))


### Bug Fixes

* **swimlane:** stop the cap-separator poke firing against ungrouped columns ([#63](https://github.com/alex-yanchenko/skaldr/issues/63)) ([c462bde](https://github.com/alex-yanchenko/skaldr/commit/c462bdeac9317677935e0662ea46c5d80279b2b0))

## [1.3.3](https://github.com/alex-yanchenko/skaldr/compare/v1.3.2...v1.3.3) (2026-07-21)


### Bug Fixes

* **swimlane:** surgical corner, cap separators, square frame edge at caps ([#61](https://github.com/alex-yanchenko/skaldr/issues/61)) ([9ab90d4](https://github.com/alex-yanchenko/skaldr/commit/9ab90d41d15e471eae0f6ccfd78f02b9434916a8))

## [1.3.2](https://github.com/alex-yanchenko/skaldr/compare/v1.3.1...v1.3.2) (2026-07-21)


### Bug Fixes

* **swimlane:** roomier ticket cells + drop the empty gutter/header corner ([#59](https://github.com/alex-yanchenko/skaldr/issues/59)) ([98a3f2b](https://github.com/alex-yanchenko/skaldr/commit/98a3f2b5989cacbebc8d5d5d69d07f7f44ab812e))

## [1.3.1](https://github.com/alex-yanchenko/skaldr/compare/v1.3.0...v1.3.1) (2026-07-21)


### Bug Fixes

* **swimlane:** columns fill available width instead of sitting at 150px ([#57](https://github.com/alex-yanchenko/skaldr/issues/57)) ([41f11bc](https://github.com/alex-yanchenko/skaldr/commit/41f11bc7b45c7756927e549e4249e3510399a7ac))

## [1.3.0](https://github.com/alex-yanchenko/skaldr/compare/v1.2.0...v1.3.0) (2026-07-21)


### Features

* **blocks:** add a per-block span width primitive ([#55](https://github.com/alex-yanchenko/skaldr/issues/55)) ([e83d83b](https://github.com/alex-yanchenko/skaldr/commit/e83d83b343f6a23bbd3597c3432c1ae9a14631fd))

## [1.2.0](https://github.com/alex-yanchenko/skaldr/compare/v1.1.0...v1.2.0) (2026-07-20)


### Features

* **swimlane:** named column axis + optional milestone group overlay ([#53](https://github.com/alex-yanchenko/skaldr/issues/53)) ([66e7c65](https://github.com/alex-yanchenko/skaldr/commit/66e7c6527a5e8719c6e9d3f430bcc5569177a180))


### Bug Fixes

* **release:** retry Homebrew formula generation to survive PyPI propagation races ([#51](https://github.com/alex-yanchenko/skaldr/issues/51)) ([806b676](https://github.com/alex-yanchenko/skaldr/commit/806b6761d65f84b9eabc8ef2c6607582d08d89e6))

## [1.1.0](https://github.com/alex-yanchenko/skaldr/compare/v1.0.1...v1.1.0) (2026-07-17)


### Features

* **badge_row:** group chips into labelled gutter rows ([#48](https://github.com/alex-yanchenko/skaldr/issues/48)) ([31697f2](https://github.com/alex-yanchenko/skaldr/commit/31697f2e9e6392534fb647ffab4d54518852c66c))
* **comparison:** per-column polarity to flip ✓/✗ colour for present-is-bad attributes ([#45](https://github.com/alex-yanchenko/skaldr/issues/45)) ([340670b](https://github.com/alex-yanchenko/skaldr/commit/340670b9f1310ae1b91570231bca69f9cbd79751))
* **flow:** let a step carry a few detail points, not just a one-liner ([#46](https://github.com/alex-yanchenko/skaldr/issues/46)) ([ea93e34](https://github.com/alex-yanchenko/skaldr/commit/ea93e348248fabf5e4e29f169d6ce41937c4ca51))
* **range:** a bar sized by numeric span, for date windows / coverage ([#47](https://github.com/alex-yanchenko/skaldr/issues/47)) ([bbf63f9](https://github.com/alex-yanchenko/skaldr/commit/bbf63f9578f81523370ec71024148a5a4cbc8eee))
* **skill:** make skaldr the default for report-shaped docs, with a markdown-destination boundary ([#50](https://github.com/alex-yanchenko/skaldr/issues/50)) ([49936e6](https://github.com/alex-yanchenko/skaldr/commit/49936e679b609328396693ff79fd478d52a39a0b))
* **status_list:** add a 'current' state for in-progress items ([#41](https://github.com/alex-yanchenko/skaldr/issues/41)) ([5495698](https://github.com/alex-yanchenko/skaldr/commit/5495698c8f95f42ef8f0df948a6957cee8f0a33b))
* **swimlane:** a lane-by-time matrix for multi-track processes ([#49](https://github.com/alex-yanchenko/skaldr/issues/49)) ([87dbadd](https://github.com/alex-yanchenko/skaldr/commit/87dbaddc5ba774774f75456646ae94cc51662472))
* **tones:** unify the tone and badge-colour vocabularies into one 8-colour palette ([#44](https://github.com/alex-yanchenko/skaldr/issues/44)) ([b5f77b9](https://github.com/alex-yanchenko/skaldr/commit/b5f77b925a6c70a529fdcda5df74ec24af6cf499))


### Bug Fixes

* **comparison:** make the highlighted column read as a panel in light theme ([#42](https://github.com/alex-yanchenko/skaldr/issues/42)) ([ae29870](https://github.com/alex-yanchenko/skaldr/commit/ae2987040385cdff1895ea1172702e62f2095ed1))

## [1.0.1](https://github.com/alex-yanchenko/skaldr/compare/v1.0.0...v1.0.1) (2026-07-16)


### Bug Fixes

* **theme:** unlayer box-sizing + body surface so an embedding host can't strand the theme ([#39](https://github.com/alex-yanchenko/skaldr/issues/39)) ([d8a2b46](https://github.com/alex-yanchenko/skaldr/commit/d8a2b464d16220336ae0afc232062db6f124cad2))

## [1.0.0](https://github.com/alex-yanchenko/skaldr/compare/v0.8.0...v1.0.0) (2026-07-15)


### ⚠ BREAKING CHANGES

* **width:** meta.width is removed. A report YAML that sets meta.width now fails the build (Meta forbids extra keys). Width is a reader-only control on the rendered page; drop meta.width from any existing spec.

### Bug Fixes

* **theme:** move color-scheme outside [@layer](https://github.com/layer) so the theme survives an embedding host ([#36](https://github.com/alex-yanchenko/skaldr/issues/36)) ([4e4067b](https://github.com/alex-yanchenko/skaldr/commit/4e4067b02fd138aa10cd6f7e3ba24d50b1e3ffd4))
* **walkthrough:** uniform step numerals, brighter in dark theme, tone as a step accent ([#34](https://github.com/alex-yanchenko/skaldr/issues/34)) ([45a69e8](https://github.com/alex-yanchenko/skaldr/commit/45a69e82ad74b4a2da12c624302c6a5a48875b5d))


### Code Refactoring

* **width:** make page width a reader-only control, not an author field ([#35](https://github.com/alex-yanchenko/skaldr/issues/35)) ([26496e9](https://github.com/alex-yanchenko/skaldr/commit/26496e944f7c5dc4827d98dfdf51dc67412ef73d))

## [0.8.0](https://github.com/alex-yanchenko/skaldr/compare/v0.7.0...v0.8.0) (2026-07-14)


### Features

* **cards:** add an optional KPI delta chip beside the value ([#28](https://github.com/alex-yanchenko/skaldr/issues/28)) ([fb29bdd](https://github.com/alex-yanchenko/skaldr/commit/fb29bdd1b9080cae4351461a756461b81707c809))
* **chart:** add a chart block — bar/line/donut as render-time inline SVG ([#25](https://github.com/alex-yanchenko/skaldr/issues/25)) ([2f8e7da](https://github.com/alex-yanchenko/skaldr/commit/2f8e7da4f45a18b2e2803bee01116965ce0db943))
* **comparison:** add a feature-matrix block (options × features) ([#29](https://github.com/alex-yanchenko/skaldr/issues/29)) ([ec65e98](https://github.com/alex-yanchenko/skaldr/commit/ec65e988f640b473b37637cc16107012ff80e8fe))
* **fan:** add a fan block for one-to-many convergence/divergence ([#31](https://github.com/alex-yanchenko/skaldr/issues/31)) ([d783042](https://github.com/alex-yanchenko/skaldr/commit/d783042e9fa73b00a72ca259b366f2aab500fde5))
* **references:** add a references block with inline [^key] citations ([#30](https://github.com/alex-yanchenko/skaldr/issues/30)) ([70cfd4a](https://github.com/alex-yanchenko/skaldr/commit/70cfd4a3177cda96272284ef7a4d667b9e69d8c4))
* **walkthrough:** add a walkthrough block — numbered steps with per-step detail columns ([#32](https://github.com/alex-yanchenko/skaldr/issues/32)) ([ca0a7e0](https://github.com/alex-yanchenko/skaldr/commit/ca0a7e02894b295c7454c5b0b66dd438af5fca6f))

## [0.7.0](https://github.com/alex-yanchenko/skaldr/compare/v0.6.0...v0.7.0) (2026-07-14)


### Features

* **cli:** --pdf renders a ready-to-share PDF via a headless browser ([#18](https://github.com/alex-yanchenko/skaldr/issues/18)) ([665edd9](https://github.com/alex-yanchenko/skaldr/commit/665edd9ccaa78e46d84b400b048c61ec14fef194))
* **print:** scale print/PDF to 0.75 for document density ([#19](https://github.com/alex-yanchenko/skaldr/issues/19)) ([1d47c82](https://github.com/alex-yanchenko/skaldr/commit/1d47c8281cc3f06257067f53081cfc509a661938))


### Bug Fixes

* **embed:** keep the corner controls + scripts, carry the title ([#15](https://github.com/alex-yanchenko/skaldr/issues/15)) ([ff84354](https://github.com/alex-yanchenko/skaldr/commit/ff8435438e626b03b8d9e85bb3a024861ea59579))
* **pdf:** correct --pdf output ordering, section expansion, and browser discovery ([#21](https://github.com/alex-yanchenko/skaldr/issues/21)) ([4917ed0](https://github.com/alex-yanchenko/skaldr/commit/4917ed00de5306c0286267fe0d119c8f317cf97d))
* **print:** keep headers with their content and stack flows vertically ([#20](https://github.com/alex-yanchenko/skaldr/issues/20)) ([c9de36a](https://github.com/alex-yanchenko/skaldr/commit/c9de36a563a80e10f8e20ae6327a023786c18d46))
* **print:** keep table groups together, break code across pages, restyle code/diff ([#22](https://github.com/alex-yanchenko/skaldr/issues/22)) ([136e914](https://github.com/alex-yanchenko/skaldr/commit/136e91481867e02e0edc8bcd1b7eec28a636d1f9))
* **print:** readable PDF — colours, unsplit rows, repeating headers ([#16](https://github.com/alex-yanchenko/skaldr/issues/16)) ([6175c84](https://github.com/alex-yanchenko/skaldr/commit/6175c8490f9034fdf29feadb0df87426fd4c7735))


### Code Refactoring

* **styles:** modernise CSS — cascade layers, nesting, logical properties ([#23](https://github.com/alex-yanchenko/skaldr/issues/23)) ([cd82051](https://github.com/alex-yanchenko/skaldr/commit/cd82051f0148b2804225d79d5935ab2670ed8808))

## [0.6.0](https://github.com/alex-yanchenko/skaldr/compare/v0.5.0...v0.6.0) (2026-07-13)


### Features

* **cli:** add --embed for publishing to a claude.ai Artifact ([#11](https://github.com/alex-yanchenko/skaldr/issues/11)) ([a0f271b](https://github.com/alex-yanchenko/skaldr/commit/a0f271b3b7b3dbc16ac832ee231107e4bfb4bd32))
* **print:** expand collapsibles and scale down for PDF ([#12](https://github.com/alex-yanchenko/skaldr/issues/12)) ([967d06b](https://github.com/alex-yanchenko/skaldr/commit/967d06b9d891d7f03951202cad9afe8577960ca1))


### Documentation

* **guide:** explain the code block's diff mode ([#14](https://github.com/alex-yanchenko/skaldr/issues/14)) ([667981d](https://github.com/alex-yanchenko/skaldr/commit/667981d0112e3a72c6ea840fdca53bd9eee56b36))
* **readme:** lead with install + usage; add Homebrew; catch up with 0.5.0 ([#10](https://github.com/alex-yanchenko/skaldr/issues/10)) ([d5ab808](https://github.com/alex-yanchenko/skaldr/commit/d5ab808ac9732f4a34ea8b4c3d13181ff563a21e))

## [0.5.0](https://github.com/alex-yanchenko/skaldr/compare/v0.4.1...v0.5.0) (2026-07-13)


### Features

* **badges:** attach badges to cards, timeline entries, and flow nodes ([#5](https://github.com/alex-yanchenko/skaldr/issues/5)) ([0e4417a](https://github.com/alex-yanchenko/skaldr/commit/0e4417ac250b87adaef659c55fe53e5c4da54bec))
* **emphasis:** row tone and grid-cell emphasis panels ([#6](https://github.com/alex-yanchenko/skaldr/issues/6)) ([227876b](https://github.com/alex-yanchenko/skaldr/commit/227876b6d2a0b212e825ea204f0ead79e57ce841))
* **flow:** add directional flow block and advertise the block palette ([#3](https://github.com/alex-yanchenko/skaldr/issues/3)) ([6e19167](https://github.com/alex-yanchenko/skaldr/commit/6e1916780802d87504a46080be95e1f0a408bc3d))
* **meta:** add an opt-in hero header (meta.hero) ([#8](https://github.com/alex-yanchenko/skaldr/issues/8)) ([73b0197](https://github.com/alex-yanchenko/skaldr/commit/73b01973a958a03335017b8a17c66f7cae086d9d))
* **table:** add an indicator column kind (colour-only status dot) ([#7](https://github.com/alex-yanchenko/skaldr/issues/7)) ([e619d56](https://github.com/alex-yanchenko/skaldr/commit/e619d5671275d7424538617df9c42b23b872b340))


### Bug Fixes

* **ci:** don't enforce uv.lock on release-please PRs ([#9](https://github.com/alex-yanchenko/skaldr/issues/9)) ([121e07b](https://github.com/alex-yanchenko/skaldr/commit/121e07bcd50f088b03ec5e0da633ac0ec63240c6))

## [0.4.1](https://github.com/alex-yanchenko/skaldr/compare/v0.4.0...v0.4.1) (2026-07-11)


### Bug Fixes

* **readme:** link both rendered samples (sales + warehouse) ([#1](https://github.com/alex-yanchenko/skaldr/issues/1)) ([150011f](https://github.com/alex-yanchenko/skaldr/commit/150011f7460d5dc2591ae95c4a533458a105e900))

## [0.4.0](https://github.com/alex-yanchenko/skaldr/compare/v0.3.3...v0.4.0) (2026-07-10)


### Features

* single authoring guide as an installable Claude skill; prune design docs ([#29](https://github.com/alex-yanchenko/skaldr/issues/29)) ([f50b5a2](https://github.com/alex-yanchenko/skaldr/commit/f50b5a256375d8fae6fd3faf79cbd7189c94061b))

## [0.3.3](https://github.com/alex-yanchenko/skaldr/compare/v0.3.2...v0.3.3) (2026-07-10)


### Bug Fixes

* --refresh the PyPI readiness poll (release-time brew push) ([#32](https://github.com/alex-yanchenko/skaldr/issues/32)) ([9ac7e5a](https://github.com/alex-yanchenko/skaldr/commit/9ac7e5a1ef38fdff5d2fd972972366b64eebef17))

## [0.3.2](https://github.com/alex-yanchenko/skaldr/compare/v0.3.1...v0.3.2) (2026-07-10)


### Bug Fixes

* wait for PyPI before regenerating the brew formula (+ manual re-sync) ([#30](https://github.com/alex-yanchenko/skaldr/issues/30)) ([a00f2ce](https://github.com/alex-yanchenko/skaldr/commit/a00f2ce7116a5799aca74961a4bafcdda013dc26))

## [0.3.1](https://github.com/alex-yanchenko/skaldr/compare/v0.3.0...v0.3.1) (2026-07-10)


### Documentation

* drop stale draft references in release.yml comments ([#27](https://github.com/alex-yanchenko/skaldr/issues/27)) ([22e0bff](https://github.com/alex-yanchenko/skaldr/commit/22e0bfffdc464f8f8fce33be2e6e37c117522c19))

## [0.3.0](https://github.com/alex-yanchenko/skaldr/compare/v0.2.0...v0.3.0) (2026-07-10)


### Features

* --enums and --styles overrides keeping the controlled-vocabulary guarantee ([#5](https://github.com/alex-yanchenko/skaldr/issues/5)) ([74b85d0](https://github.com/alex-yanchenko/skaldr/commit/74b85d0c62adadc4f9f806db68f489b952f9d42e))
* auto % of total per count; DRAFTED legend allows business-only proposals ([7ca2e8d](https://github.com/alex-yanchenko/skaldr/commit/7ca2e8d1ffad8ceb5162b3dbf677f96577b84bdf))
* blocks content model + renderer for the full v1 component set ([#12](https://github.com/alex-yanchenko/skaldr/issues/12)) ([a6514e9](https://github.com/alex-yanchenko/skaldr/commit/a6514e91777c9a564c854182e69addd858672311))
* bounded 6-column grid block with depth-2 nesting [M6b] ([#17](https://github.com/alex-yanchenko/skaldr/issues/17)) ([1cee5de](https://github.com/alex-yanchenko/skaldr/commit/1cee5de2020a78c8845202f2a24d1b2121f38dae))
* **controls:** hidable corner menu with theme + width switchers ([#23](https://github.com/alex-yanchenko/skaldr/issues/23)) ([16610e1](https://github.com/alex-yanchenko/skaldr/commit/16610e1207576c16162d3ebf284f74341cf20c8b))
* data-driven generator for issues & fixes review pages ([92552f5](https://github.com/alex-yanchenko/skaldr/commit/92552f53718e64b8d63cee7bd25afebd015fcc78))
* **design:** dark mode via theme-aware light-dark() palette ([#22](https://github.com/alex-yanchenko/skaldr/issues/22)) ([8b0b9a0](https://github.com/alex-yanchenko/skaldr/commit/8b0b9a02ccb14a3f2d7fb8f964e2babd3cd796f4))
* **design:** soft-shadow panel family + contained-card table ([#21](https://github.com/alex-yanchenko/skaldr/issues/21)) ([cd7cc8a](https://github.com/alex-yanchenko/skaldr/commit/cd7cc8a2c59da5b57aa232e3840d649798b03b59))
* legend group explaining the two fix-detail labels ([f90003d](https://github.com/alex-yanchenko/skaldr/commit/f90003d7ca97f0b3a6a682ee690a54240f305700))
* **meta:** page width modes — default/wide/full [M6a] ([#16](https://github.com/alex-yanchenko/skaldr/issues/16)) ([f972f9c](https://github.com/alex-yanchenko/skaldr/commit/f972f9ce47869c95bcdef5ac97c53c2e50951389))
* **security:** lock down every page with a Content-Security-Policy meta ([#24](https://github.com/alex-yanchenko/skaldr/issues/24)) ([d0bdc16](https://github.com/alex-yanchenko/skaldr/commit/d0bdc16c7ef7cc437729e0f4771d8fbd410a24bd))
* split legend into titled issue-type and fix-status groups ([570f274](https://github.com/alex-yanchenko/skaldr/commit/570f2748e3abeff78e70621e6a3acfaddd632cfa))
* **table:** proportional column width weights [M6c] ([#18](https://github.com/alex-yanchenko/skaldr/issues/18)) ([5ca06a5](https://github.com/alex-yanchenko/skaldr/commit/5ca06a565e6c5084f111a9f1b273f50483c2ba13))
* TO_WORK note replaces the 'not drafted' placeholder when present ([11ec975](https://github.com/alex-yanchenko/skaldr/commit/11ec9757a2175502223fc1e44788ffe5c62252bb))


### Bug Fixes

* darken fix-column text for readability ([1f74705](https://github.com/alex-yanchenko/skaldr/commit/1f747057ee22580aec92cd6de50b2ab7803c9227))
* **release:** refresh uv.lock on the release pr so --locked ci passes ([#7](https://github.com/alex-yanchenko/skaldr/issues/7)) ([4409117](https://github.com/alex-yanchenko/skaldr/commit/440911709dbca4f0f605df911741eabedf07f6c2))
* valid image data-URI, meter alignment in narrow cells, per-page skaldr credit ([#20](https://github.com/alex-yanchenko/skaldr/issues/20)) ([3800275](https://github.com/alex-yanchenko/skaldr/commit/3800275b1fbda8edda3a3c4616022b70ec67e391))


### Documentation

* authoring guide [M5] ([#14](https://github.com/alex-yanchenko/skaldr/issues/14)) ([8b3cef9](https://github.com/alex-yanchenko/skaldr/commit/8b3cef93542cf9d8f2ef5026b9e58d5f09697db1))
* **design:** bounded grid layout + page width modes [M6] ([#15](https://github.com/alex-yanchenko/skaldr/issues/15)) ([81d8f6f](https://github.com/alex-yanchenko/skaldr/commit/81d8f6f187123f1f12cb9753ef9e95713f8f6596))
* **schema:** describe every content-file field + enforcing test [M5] ([#13](https://github.com/alex-yanchenko/skaldr/issues/13)) ([d45bec3](https://github.com/alex-yanchenko/skaldr/commit/d45bec38e1de697befccfb3954da418e107de930))
* skaldr v1 component & visual spec + rendered reference ([#11](https://github.com/alex-yanchenko/skaldr/issues/11)) ([d4d416c](https://github.com/alex-yanchenko/skaldr/commit/d4d416cbd4d8358451fcb9ecae5a3414ee769397))
* skaldr v1 design and handover document ([#8](https://github.com/alex-yanchenko/skaldr/issues/8)) ([81bffc9](https://github.com/alex-yanchenko/skaldr/commit/81bffc98b4e34fa9d9ce91bbe12039dd37c4e9a8))

## [0.2.0](https://github.com/alex-yanchenko/skaldr/compare/v0.1.0...v0.2.0) (2026-07-10)


### Features

* --enums and --styles overrides keeping the controlled-vocabulary guarantee ([#5](https://github.com/alex-yanchenko/skaldr/issues/5)) ([74b85d0](https://github.com/alex-yanchenko/skaldr/commit/74b85d0c62adadc4f9f806db68f489b952f9d42e))
* auto % of total per count; DRAFTED legend allows business-only proposals ([7ca2e8d](https://github.com/alex-yanchenko/skaldr/commit/7ca2e8d1ffad8ceb5162b3dbf677f96577b84bdf))
* blocks content model + renderer for the full v1 component set ([#12](https://github.com/alex-yanchenko/skaldr/issues/12)) ([a6514e9](https://github.com/alex-yanchenko/skaldr/commit/a6514e91777c9a564c854182e69addd858672311))
* bounded 6-column grid block with depth-2 nesting [M6b] ([#17](https://github.com/alex-yanchenko/skaldr/issues/17)) ([1cee5de](https://github.com/alex-yanchenko/skaldr/commit/1cee5de2020a78c8845202f2a24d1b2121f38dae))
* data-driven generator for issues & fixes review pages ([92552f5](https://github.com/alex-yanchenko/skaldr/commit/92552f53718e64b8d63cee7bd25afebd015fcc78))
* legend group explaining the two fix-detail labels ([f90003d](https://github.com/alex-yanchenko/skaldr/commit/f90003d7ca97f0b3a6a682ee690a54240f305700))
* **meta:** page width modes — default/wide/full [M6a] ([#16](https://github.com/alex-yanchenko/skaldr/issues/16)) ([f972f9c](https://github.com/alex-yanchenko/skaldr/commit/f972f9ce47869c95bcdef5ac97c53c2e50951389))
* split legend into titled issue-type and fix-status groups ([570f274](https://github.com/alex-yanchenko/skaldr/commit/570f2748e3abeff78e70621e6a3acfaddd632cfa))
* **table:** proportional column width weights [M6c] ([#18](https://github.com/alex-yanchenko/skaldr/issues/18)) ([5ca06a5](https://github.com/alex-yanchenko/skaldr/commit/5ca06a565e6c5084f111a9f1b273f50483c2ba13))
* TO_WORK note replaces the 'not drafted' placeholder when present ([11ec975](https://github.com/alex-yanchenko/skaldr/commit/11ec9757a2175502223fc1e44788ffe5c62252bb))


### Bug Fixes

* darken fix-column text for readability ([1f74705](https://github.com/alex-yanchenko/skaldr/commit/1f747057ee22580aec92cd6de50b2ab7803c9227))
* **release:** refresh uv.lock on the release pr so --locked ci passes ([#7](https://github.com/alex-yanchenko/skaldr/issues/7)) ([4409117](https://github.com/alex-yanchenko/skaldr/commit/440911709dbca4f0f605df911741eabedf07f6c2))


### Documentation

* authoring guide [M5] ([#14](https://github.com/alex-yanchenko/skaldr/issues/14)) ([8b3cef9](https://github.com/alex-yanchenko/skaldr/commit/8b3cef93542cf9d8f2ef5026b9e58d5f09697db1))
* **design:** bounded grid layout + page width modes [M6] ([#15](https://github.com/alex-yanchenko/skaldr/issues/15)) ([81d8f6f](https://github.com/alex-yanchenko/skaldr/commit/81d8f6f187123f1f12cb9753ef9e95713f8f6596))
* **schema:** describe every content-file field + enforcing test [M5] ([#13](https://github.com/alex-yanchenko/skaldr/issues/13)) ([d45bec3](https://github.com/alex-yanchenko/skaldr/commit/d45bec38e1de697befccfb3954da418e107de930))
* skaldr v1 component & visual spec + rendered reference ([#11](https://github.com/alex-yanchenko/skaldr/issues/11)) ([d4d416c](https://github.com/alex-yanchenko/skaldr/commit/d4d416cbd4d8358451fcb9ecae5a3414ee769397))
* skaldr v1 design and handover document ([#8](https://github.com/alex-yanchenko/skaldr/issues/8)) ([81bffc9](https://github.com/alex-yanchenko/skaldr/commit/81bffc98b4e34fa9d9ce91bbe12039dd37c4e9a8))
