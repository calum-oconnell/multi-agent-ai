# Multi-Agent AI Development System

## Overview

A Python application coordinates three locally hosted AI models through Ollama.

Each model has a specialised responsibility.

## Agent Roles

### DeepSeek R1
Responsible for planning and breaking tasks intosmaller steps.

### Qwen2.5-Coder
Responsible for generating code and implementing corrections.

### Qwen3
Responsible for reviewing generated code and providing feedback.

## Workflow

1. User submits a programming task.
2. Reasoner creates a plan.
3. Coder generates the implementation.
4. Reviewer checks the generated code.
5. Reviewer provides feedback if corrections are needed.
6. Coder attempts to fix the problems.
7. Final output is presented to the user.

## Complexity Modes

| Mode | Review Attempts |

| Low | 0 |
| Medium | 1 |
| High | 3 |
| Maximum | 5 |

Low complexity skips planning and reviewing.

Higher settings introduce additional planning and review stages.

## Persistent Project Memory

The application reads an external memory.txt file.

Its contents are included in the prompts sent to the models.

This provides persistent project context between sessions without modifying model weights.

## Language Support

The system is designed to generate code in multiple programming languages.

Python and JavaScript generation have been tested.

Potential languages include:

- Python
- JavaScript
- HTML and CSS
- Rust
- C and C++
- C#
- GDScript
- PowerShell
- Bash
- SQL

## Current Limitations

- Generated code is displayed, not automatically executed.
- No automated testing is implemented.
- No automatic filesystem modification.
- Language-specific validation is not implemented.

## Future Development

- Controlled filesystem access.
- Permission-based terminal execution.
- Automated testing.
- Improved agent memory.
- Expanded language support.
