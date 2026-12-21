---
name: pixeltomotion-code-readability
description: Improve readability of PixelToMotion Python and C/C++ code and apply the approved branded file header across all owned repositories. Use for dense one-line code, missing blank lines, long expressions, source generation and cross-repository header audits.
---

# PixelToMotion code readability

Apply the user's approved conventions across all actual PixelToMotion repositories, not just ISP. Resolve workspace links to the canonical Git repository and work there. Read its AGENTS.md and relevant tests before editing. Never rewrite frozen snapshots, archived native inputs, third-party sources, dependency installations or hardware originals.

## Approved file header

Every owned code file, test, script, template and generated source carries the centered PixelToMotion name and these aligned fields, using its language's comment syntax.

- Author is PixelToMotion.
- Website is https://www.pixeltomotion.com.
- WeChat is PixelToMotion.
- File is its output basename.
- Date is a stable ISO date. Preserve existing dates. Previously undated files use the explicit 2026-12-15 baseline, without claiming an earlier creation date.
- Description briefly states the file's actual function.

Preserve shebangs, Python encoding declarations, HTML doctypes and original license/copyright notices. Do not insert comments into JSON or binary files. No external reference sample identity, code, constants or paths belong in the header. Generators must produce the same final header. Formatting does not establish authorship of vendor code.

## Python and C/C++ readability

Use four-space indentation and a default 88-character Python / 100-character C line width, honoring a repository's established requirements. Expand independent semicolon-separated statements and inline control flow. Keep one action per line. Separate functions and methods, guard checks, initialization, computation, validation and output phases with purposeful blank lines. Do not put a blank line after every statement.

Group imports without changing their execution order. Break long argument lists, conditions and data construction across lines. Use descriptive local names and explaining intermediate variables when they remove a dense expression. Prefer named constants for meaningful limits, format codes, precision, strides, rounding and clipping. Preserve numerical types, signedness, arithmetic order, protocol layouts, API names and error behavior. Consider functional helpers for a large routine, but do not change an API or language/runtime version merely to satisfy a generic upstream suggestion.

Use Black or Ruff formatting for Python and clang-format for C/C++. These tools handle mechanical layout. Manually inspect logical grouping and the files the user identified. Formatting embedded source strings requires the responsible generator's output step, not replacing string contents without reviewing their contract.

Before broad changes capture an explicit file manifest and original bytes. Exclude snapshot/source_snapshot/immutable/archive directories even if they are outside build/. Apply only the planned batch and check for concurrent edits before every write. Preserve Python ASTs for layout-only changes and compare native C lexical tokens. Record intentional refactors separately. Run the existing focused behavior tests for touched components. Keep tool versions, commands and checks with the local report. Header changes affect source hashes and diagnostic line numbers, so old native results remain attached to their original snapshots.

For subsequent development, apply headers and formatting in the owning generator or owned file scope. Do not run a background whole-workspace mutation watcher. A newly authorized all-repository cleanup is a planned batch and must report its actual scope and exceptions.

## GitHub skill references

The separately installed python-code-style skill comes from https://github.com/wshobson/agents/tree/main/plugins/python-development/skills/python-code-style. The readable-cpp skill comes from https://github.com/crazyguitar/cppcheatsheet/tree/master/skills/readable-cpp. These provide naming, structure and formatter guidance. This project's chosen widths, runtime, fixed numeric interfaces and header are authoritative. Their optional modernization, argument-count and depth recommendations do not authorize semantic or API changes during formatting.

Resolve `scripts/audit_headers.py` relative to this skill's `SKILL.md`. When installed in the user skill directory, run this from a single repository root.

```sh
python3 "$HOME/.agents/skills/pixeltomotion-code-readability/scripts/audit_headers.py" --repo .
```

For a cross-project audit, run the following from the PixelToMotion workspace root. This includes sibling repositories and independent board repositories in the sibling `pixeltomotion_hardware/` directory.

```sh
python3 skills/pixeltomotion-code-readability/scripts/audit_headers.py --workspace . --report build/header_audit.json
```

It reports missing and duplicate headers separately and records excluded paths. It performs no source mutation. Frozen reports whose source hashes differ after a style batch stay historical. Validate regenerated replay evidence in an isolated directory rather than replacing old report hashes.


## C/C++ function separation

Check the boundary between every function definition, including adjacent static helpers. A formatter configuration that only preserves existing blank lines is insufficient. Set SeparateDefinitionBlocks to Always in clang-format, and verify an empty line between consecutive definitions. Keep function-leading comments attached to their function. Validate macros after C phase-two line splicing, using native Clang lexical tokens when raw strings or macro continuations defeat a conservative lexer.

## FPGA and HDL readability

Apply the same readability care to Verilog/SystemVerilog and FPGA wrappers. Put each port, net/register declaration, named parameter and named instance connection on its own line. Group ports and declarations by actual clocks, resets, CFG, LUT, STT, input and output paths. Leave a blank line between declarations, instances, processes and distinct functions. Expand compressed begin/end, conditionals and assignments. Align locally using four-space indentation, preserving module/instance names and actual board interfaces.

Honor the ISP-specific non-ANSI style where it applies. Existing board ANSI ports can stay ANSI. Expanding a comma-separated declaration repeats its exact type, range, signedness and attributes. Verify the original and resulting port names, directions, widths and net types, and compare native HDL tokens after the same declaration expansion. Preserve attributes, macro definition adjacency, conditional compilation and timing controls. A formatting check or port comparison does not establish synthesis, timing or physical function. Keep immutable original snapshots and report the exact source hashes of each authorized batch.
