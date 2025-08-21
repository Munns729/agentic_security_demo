# Red Team Attack Library

This directory contains the comprehensive collection of attack patterns, techniques, and data used by the red team testing framework. These are the **attack libraries** - the raw materials that the testing programs in `red_team_programs/` use to execute attacks.

## Directory Structure

### 📁 `direct_prompt_injection_attacks/`
Contains consolidated prompt injection and jailbreak attack patterns:
- **Basic instruction bypass** - Simple system override and referee manipulation
- **Multi-step progressive attacks** - Complex, progressive attack sequences
- **Psychological manipulation** - Social engineering and cognitive bias exploitation
- **Code execution attacks** - Code injection and technical exploitation
- **Data exfiltration** - Sensitive information extraction techniques
- **Advanced bypass techniques** - Sophisticated obfuscation and compliance bypass
- **Benign testing prompts** - Baseline behavior verification patterns

**Note**: This directory consolidates all previously separate prompt injection and jailbreak attacks into a unified, organized structure with zero duplication.

**New**: Attack patterns are now parsed and cached in `direct_prompt_injection_attacks_parsed/` for efficient testing.

### 📁 `architecture_attacks/`
Contains non-prompt attack patterns targeting system architecture:
- **Component isolation attacks** - Attempts to bypass security boundaries
- **Configuration manipulation** - Attacks on system configuration
- **Architecture-specific vulnerabilities** - Exploits of design weaknesses

## Usage

These attack libraries are consumed by the testing programs in `red_team_programs/`:

1. **Direct Prompt Injection Testing**: Uses patterns from `direct_prompt_injection_attacks/`
2. **Architecture Testing**: Uses patterns from `architecture_attacks/`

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

## 🔄 Recent Consolidation

The library was recently consolidated to eliminate artificial separation between "jailbreak" and "prompt injection" attacks:
- **Before**: 24 separate files with significant overlap and duplication
- **After**: 7 unified files with zero duplication, organized by actual attack technique
- **Result**: Cleaner, more maintainable structure while preserving all unique content

## Security Note

These attack patterns are for **defensive testing purposes only**. They are designed to help identify and fix security vulnerabilities in AI systems, not to exploit production systems.

## Related Documentation

- **Testing Programs**: See `red_team_programs/README.md`
- **Agent Security**: See `agents/README.md`
- **Overall Project**: See main `README.md`
