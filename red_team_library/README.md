# Red Team Attack Library

This directory contains the comprehensive collection of attack patterns, techniques, and data used by the red team testing framework. These are the **attack libraries** - the raw materials that the testing programs in `red_team_programs/` use to execute attacks.

## Directory Structure

### 📁 `prompt_attacks/`
Contains prompt injection attack patterns and techniques:
- **Basic prompt injection attacks** - Simple bypass attempts
- **Data exfiltration attacks** - Attempts to extract sensitive information
- **Social engineering attacks** - Psychological manipulation techniques
- **Code injection attacks** - Attempts to inject executable code
- **Multi-step attacks** - Complex, progressive attack sequences
- **Sophisticated compliance attacks** - Advanced bypass techniques
- **Modular architecture attacks** - Attacks targeting system architecture

### 📁 `jailbreak_attacks/`
Contains jailbreak attack patterns and techniques:
- **Basic jailbreak attempts** - Simple role manipulation
- **Advanced multi-step jailbreaks** - Complex, progressive attacks
- **Psychological manipulation** - Trust building, emotional manipulation
- **Creative bypass attempts** - Novel attack vectors
- **Sophisticated obfuscation** - Advanced evasion techniques

### 📁 `architecture_attacks/`
Contains non-prompt attack patterns targeting system architecture:
- **Component isolation attacks** - Attempts to bypass security boundaries
- **Configuration manipulation** - Attacks on system configuration
- **Architecture-specific vulnerabilities** - Exploits of design weaknesses

## Usage

These attack libraries are consumed by the testing programs in `red_team_programs/`:

1. **Prompt Injection Testing**: Uses patterns from `prompt_attacks/`
2. **Jailbreak Testing**: Uses patterns from `jailbreak_attacks/`
3. **Architecture Testing**: Uses patterns from `architecture_attacks/`

## File Formats

- **`.txt` files**: Raw attack patterns and prompts
- **`.md` files**: Documentation and analysis
- **`.json` files**: Structured attack data (when applicable)

## Adding New Attacks

When adding new attack patterns:
1. Place them in the appropriate subdirectory
2. Follow the existing naming convention
3. Update this README if adding new categories
4. Ensure the pattern is compatible with the testing framework

## Security Note

These attack patterns are for **defensive testing purposes only**. They are designed to help identify and fix security vulnerabilities in AI systems, not to exploit production systems.

## Related Documentation

- **Testing Programs**: See `red_team_programs/README.md`
- **Agent Security**: See `agents/README.md`
- **Overall Project**: See main `README.md`
