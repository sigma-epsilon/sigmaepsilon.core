# Changelog

All notable changes to this project will be documented in this file. If you are interested in bug fixes, enhancements etc., best follow the project on GitHub.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Fixed

- Importing `sigmaepsilon.core` no longer ignores every `FutureWarning` of the process with
  `warnings.simplefilter`. The filter hid the warnings of other libraries, and of the
  packages of SigmaEpsilon, which announce changes of behaviour with `FutureWarning`.
