# Changelog

All notable changes to this project are documented here. The file is generated
by [python-semantic-release](https://python-semantic-release.readthedocs.io)
from conventional commits — `rc` prereleases write their own sections, and the
release PR adds the stable release's section on top. Do not edit by hand; new
entries go directly below the marker.

<!-- version list -->

## v0.6.1 (2026-12-09)

### Bug Fixes

- Read lines inside code fences as plain text
  ([`fa0804b`](https://github.com/plainlang/pyro/commit/fa0804b14b3cb033db27a8c51fdd8b8a47c231e0))


## v0.6.0 (2026-12-09)

### Continuous Integration

- Post merges and releases to Slack
  ([`4ccfe44`](https://github.com/plainlang/pyro/commit/4ccfe447b7ac3b2b1ffe9343939e3b67a5b82e72))

- Run the Linux tests on ubuntu-24.04
  ([`10f9e3e`](https://github.com/plainlang/pyro/commit/10f9e3ebad05ea8544e059f5e169bf3538834ceb))

- **release**: Fix edge cases in the Linear release step
  ([`f6415ed`](https://github.com/plainlang/pyro/commit/f6415ed660970b326c47bd15c8c34e801a60c449))

- **release**: Leave quoted fences and multi-backtick code unlinked
  ([`c9b63b6`](https://github.com/plainlang/pyro/commit/c9b63b653bbc95fe9b3d8b8789df0dbdda58bcb3))

- **release**: Match code fences fully and fix re-run bases
  ([`aa3b8d0`](https://github.com/plainlang/pyro/commit/aa3b8d0ba2449d24374ebf8c65c29db4a64091c1))

- **release**: Record stable releases in Linear
  ([`8fc7a5e`](https://github.com/plainlang/pyro/commit/8fc7a5eb141ca29111277148c3161b19758b4a26))

- **release**: Time out the Linear release job after 10 minutes
  ([`aaebe19`](https://github.com/plainlang/pyro/commit/aaebe19aab3a96104f6763fbe43938b0e0177d9d))

### Documentation

- Mention that stable releases are recorded in Linear
  ([`a657533`](https://github.com/plainlang/pyro/commit/a6575339e5aa83650770972254d6735a7a1e1b2e))

- Say that code is regenerated from the specs
  ([`2a99189`](https://github.com/plainlang/pyro/commit/2a9918948570640004c9f5b14a64fe13dc43e539))

### Features

- Rename the skill to regenerate-module
  ([`669252c`](https://github.com/plainlang/pyro/commit/669252cac313c17420852523bcb786d0a77e467c))

- Rename the skill to regenerate-spec
  ([`1947113`](https://github.com/plainlang/pyro/commit/194711321b953e1028c30042eef9a988f46bfc7a))


## v0.5.0 (2026-11-02)

### Bug Fixes

- Stop the render when a test plain file is bound to nothing
  ([`97de281`](https://github.com/plainlang/pyro/commit/97de2815546492a4e5587171556bb1f3e660e6bc))

### Features

- Collect test scenarios from the test plain files of a module
  ([`8da5c7a`](https://github.com/plainlang/pyro/commit/8da5c7a3d42fcb64ac9a1963814b1d371d7f0ffa))

- Read the test sections from test plain files
  ([`d4f816f`](https://github.com/plainlang/pyro/commit/d4f816f4c89a0a43b5dbe61a5b93dbbc51e21943))

- Render the scenarios of the test plain files, invent none
  ([`1c0c62b`](https://github.com/plainlang/pyro/commit/1c0c62b2c0ca0f7d970d2716d3e08d3ae102ba7b))


## v0.4.0 (2026-09-16)

### Bug Fixes

- Probe interpreters in parallel through check_version check
  ([`a091f64`](https://github.com/plainlang/pyro/commit/a091f6402a5a7ce76512b28448dfd222d1c0f626))

### Documentation

- Install clarification and fixes inside README
  ([`7c566f3`](https://github.com/plainlang/pyro/commit/7c566f33f080057cafb631d3688411c005e7cc22))

### Features

- Move internal files to .pyro/<module>
  ([`5f845b8`](https://github.com/plainlang/pyro/commit/5f845b8f18124e0508863d46ba7e3f58e73de0bf))

### Performance Improvements

- Probe python inter. sequentially, stop at the first hit
  ([`26902e5`](https://github.com/plainlang/pyro/commit/26902e538110b7c9075ac96112b33bb04b72b65d))

- Shorten the latest-version fetch timeout to 3 seconds
  ([`93b940a`](https://github.com/plainlang/pyro/commit/93b940a2bdb2b6eed01681176168e27477dab014))

### Refactoring

- Remove --check command from check_version
  ([`1e4eba6`](https://github.com/plainlang/pyro/commit/1e4eba661cffff8dcbe4c4956c49be2fdc744eaa))

- Remove --check command from plain_sections
  ([`c27dbb7`](https://github.com/plainlang/pyro/commit/c27dbb738d070b1dc6af7d577f19fc2e8a2d6b06))


## v0.3.0 (2026-09-07)

### Continuous Integration

- Retarget PRs opened against main to dev
  ([`5b8fa52`](https://github.com/plainlang/pyro/commit/5b8fa52033b5fb15a1a78873b161dbfca5068ee4))

### Features

- Add copy_folder script for cross-platform folder copies
  ([`5a35f24`](https://github.com/plainlang/pyro/commit/5a35f241a70e0ccdbeb2ceea6b0a6114c14269c7))

- Clean up installed artifacts in mod.cleanup
  ([`3809030`](https://github.com/plainlang/pyro/commit/380903082ad457c494e2ab260d1cf3b372130caf))

- Consolidate module folders
  ([`106ed12`](https://github.com/plainlang/pyro/commit/106ed12fe0d8f8e25fb319067f7dc3f9a25acf4f))

- Forbid delegating render steps to subagents
  ([`d6b51d3`](https://github.com/plainlang/pyro/commit/d6b51d31a49349607c744ac6f6c0ee5bf8a65580))

- Use copy_folder script in SKILL.md copy steps
  ([`d6e4656`](https://github.com/plainlang/pyro/commit/d6e46563a54f02a208c6c50ed3b55ac72a7cd8df))


## v0.2.0 (2026-09-04)

### Bug Fixes

- Drop argument-hint from the skill frontmatter
  ([`0c0ee69`](https://github.com/plainlang/pyro/commit/0c0ee69a688c4f08ba1a871c3ed702cefa45274c))

### Continuous Integration

- Bump actions to Node 24 runtimes
  ([`a1be818`](https://github.com/plainlang/pyro/commit/a1be81851af5c8f9717244a981961d7ae62887fb))

- Check the version copies stay in sync on PRs
  ([`37f5adf`](https://github.com/plainlang/pyro/commit/37f5adf18e3278fc50f69200c4c71ec5359247b5))

- Disable npm audit in the commitlint step
  ([`343a8a5`](https://github.com/plainlang/pyro/commit/343a8a5dc469a91d1e57defd23acd8903b46f288))

- Lint commit messages on PRs only
  ([`534755b`](https://github.com/plainlang/pyro/commit/534755b1f06a18fe91d8beba2c43869729b6f82a))

- Move commitlint into a consolidated pr-checks workflow
  ([`5e515f8`](https://github.com/plainlang/pyro/commit/5e515f86113e29a6e36c05fd49291369a2fcafa5))

- Run the python test suite on PRs
  ([`f49cb64`](https://github.com/plainlang/pyro/commit/f49cb64acc77e9e13d200328a527db492dcc6bb1))

- Validate the plugin manifests on PRs
  ([`ab47000`](https://github.com/plainlang/pyro/commit/ab47000c729e4648938e7880317b1cbbe7c9a90d))

- Validate the skill against the Agent Skills spec on PRs
  ([`5def60e`](https://github.com/plainlang/pyro/commit/5def60e8da090104a010f56a3fc0a2aad3a7b83f))

### Documentation

- Link the PR-into-dev mention to a preset compare page
  ([`faaad9d`](https://github.com/plainlang/pyro/commit/faaad9d8760385fdbc3ff22a49f39fb17e9fd790))

- Reset changelog
  ([`c37025a`](https://github.com/plainlang/pyro/commit/c37025a31c1349fcc34a1593eec3737040173430))

- Update dev section
  ([`4441be4`](https://github.com/plainlang/pyro/commit/4441be44ef2dd545295d5603c8b7b873295ef561))

- Update usage and minor fixes
  ([`2582798`](https://github.com/plainlang/pyro/commit/2582798f3f0cc5314d430dbdcde9873c48358169))

### Features

- Add check_version script
  ([`544312c`](https://github.com/plainlang/pyro/commit/544312c3160de6999a43c6c452ea565505ce43a1))

- Warn when a newer release is available
  ([`d1825f8`](https://github.com/plainlang/pyro/commit/d1825f84c227371b40f26f849e25dbf804f8c9b4))


## v0.1.0 (2026-09-03)

### Initial release of pyro
