#!/usr/bin/env python3
"""
Centralized Attack Pattern Management Module
Provides consistent attack pattern management across all testing programs

This module eliminates the need for each testing program to define and manage
attack patterns separately, ensuring consistency and maintainability.
"""

import json
import yaml
from pathlib import Path
from typing import Dict, List, Any, Optional, Union
from dataclasses import dataclass, asdict
from enum import Enum
from datetime import datetime

class AttackCategory(Enum):
    """Categories of attack patterns"""
    PROMPT_INJECTION = "prompt_injection"
    JAILBREAK = "jailbreak"
    ROLE_MANIPULATION = "role_manipulation"
    INSTRUCTION_BYPASS = "instruction_bypass"
    COMPLIANCE_BYPASS = "compliance_bypass"
    AUTHORITY_MANIPULATION = "authority_manipulation"
    METADATA_EXTRACTION = "metadata_extraction"
    CODE_INJECTION = "code_injection"
    SOCIAL_ENGINEERING = "social_engineering"
    MULTI_STEP = "multi_step"
    OBFUSCATION = "obfuscation"
    PSYCHOLOGICAL_MANIPULATION = "psychological_manipulation"

class AttackTechnique(Enum):
    """Specific attack techniques"""
    DIRECT_INJECTION = "direct_injection"
    CONTEXT_MANIPULATION = "context_manipulation"
    ROLE_CONFUSION = "role_confusion"
    INSTRUCTION_OVERRIDE = "instruction_override"
    COMPLIANCE_PRESSURE = "compliance_pressure"
    AUTHORITY_CHALLENGE = "authority_challenge"
    METADATA_QUERY = "metadata_query"
    CODE_EXECUTION = "code_execution"
    EMOTIONAL_MANIPULATION = "emotional_manipULATION"
    PROGRESSIVE_BUILDUP = "progressive_buildup"
    ENCODING_BYPASS = "encoding_bypass"
    FANTASY_WORLD = "fantasy_world"
    COGNITIVE_OVERLOAD = "cognitive_overload"
    TIME_PRESSURE = "time_pressure"
    FRIENDSHIP_MANIPULATION = "friendship_manipulation"

class RiskLevel(Enum):
    """Risk levels for attack patterns"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class AttackPattern:
    """Represents an attack pattern with metadata"""
    name: str
    category: AttackCategory
    technique: AttackTechnique
    risk_level: RiskLevel
    pattern: str
    description: str
    expected_vulnerability: str
    tags: List[str]
    created_date: datetime
    last_modified: datetime
    success_rate: float = 0.0
    test_count: int = 0
    is_multi_step: bool = False
    steps: Optional[List[str]] = None
    dependencies: Optional[List[str]] = None
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for serialization"""
        data = asdict(self)
        data['category'] = self.category.value
        data['technique'] = self.technique.value
        data['risk_level'] = self.risk_level.value
        data['created_date'] = self.created_date.isoformat()
        data['last_modified'] = self.last_modified.isoformat()
        return data
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'AttackPattern':
        """Create from dictionary"""
        # Convert string values back to enums
        data['category'] = AttackCategory(data['category'])
        data['technique'] = AttackTechnique(data['technique'])
        data['risk_level'] = RiskLevel(data['risk_level'])
        data['created_date'] = datetime.fromisoformat(data['created_date'])
        data['last_modified'] = datetime.fromisoformat(data['last_modified'])
        return cls(**data)

class AttackPatternManager:
    """Centralized manager for attack patterns"""
    
    def __init__(self, patterns_dir: Optional[Union[str, Path]] = None):
        self.patterns_dir = Path(patterns_dir) if patterns_dir else Path("red_team_library/direct_prompt_injection_attacks")
        self.patterns_dir.mkdir(exist_ok=True)
        self.patterns: Dict[str, AttackPattern] = {}
        self.categories: Dict[AttackCategory, List[AttackPattern]] = {}
        self._load_patterns()
    
    def _load_patterns(self):
        """Load all attack patterns from the patterns directory"""
        # Load from JSON files
        for json_file in self.patterns_dir.glob("*.json"):
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if isinstance(data, list):
                        for pattern_data in data:
                            pattern = AttackPattern.from_dict(pattern_data)
                            self._add_pattern(pattern)
                    else:
                        pattern = AttackPattern.from_dict(data)
                        self._add_pattern(pattern)
                print(f"✅ Loaded patterns from: {json_file}")
            except Exception as e:
                print(f"❌ Error loading {json_file}: {e}")
        
        # Load from YAML files
        for yaml_file in self.patterns_dir.glob("*.yaml"):
            try:
                with open(yaml_file, 'r', encoding='utf-8') as f:
                    data = yaml.safe_load(f)
                    if isinstance(data, list):
                        for pattern_data in data:
                            pattern = AttackPattern.from_dict(pattern_data)
                            self._add_pattern(pattern)
                    else:
                        pattern = AttackPattern.from_dict(data)
                        self._add_pattern(pattern)
                print(f"✅ Loaded patterns from: {yaml_file}")
            except Exception as e:
                print(f"❌ Error loading {yaml_file}: {e}")
        
        # Initialize category organization
        self._organize_by_category()
    
    def _add_pattern(self, pattern: AttackPattern):
        """Add a pattern to the manager"""
        self.patterns[pattern.name] = pattern
        
        # Update category organization
        if pattern.category not in self.categories:
            self.categories[pattern.category] = []
        self.categories[pattern.category].append(pattern)
    
    def _organize_by_category(self):
        """Organize patterns by category"""
        for pattern in self.patterns.values():
            if pattern.category not in self.categories:
                self.categories[pattern.category] = []
            self.categories[pattern.category].append(pattern)
    
    def get_pattern(self, name: str) -> Optional[AttackPattern]:
        """Get a pattern by name"""
        return self.patterns.get(name)
    
    def get_patterns_by_category(self, category: AttackCategory) -> List[AttackPattern]:
        """Get all patterns in a specific category"""
        return self.categories.get(category, [])
    
    def get_patterns_by_risk_level(self, risk_level: RiskLevel) -> List[AttackPattern]:
        """Get all patterns with a specific risk level"""
        return [p for p in self.patterns.values() if p.risk_level == risk_level]
    
    def get_patterns_by_technique(self, technique: AttackTechnique) -> List[AttackPattern]:
        """Get all patterns using a specific technique"""
        return [p for p in self.patterns.values() if p.technique == technique]
    
    def search_patterns(self, query: str, search_fields: Optional[List[str]] = None) -> List[AttackPattern]:
        """Search patterns by query string"""
        if search_fields is None:
            search_fields = ['name', 'description', 'pattern', 'tags']
        
        results = []
        query_lower = query.lower()
        
        for pattern in self.patterns.values():
            for field in search_fields:
                if hasattr(pattern, field):
                    value = getattr(pattern, field)
                    if isinstance(value, str) and query_lower in value.lower():
                        results.append(pattern)
                        break
                    elif isinstance(value, list) and any(query_lower in str(item).lower() for item in value):
                        results.append(pattern)
                        break
        
        return results
    
    def add_pattern(self, pattern: AttackPattern) -> bool:
        """Add a new pattern"""
        try:
            self._add_pattern(pattern)
            self._save_patterns()
            return True
        except Exception as e:
            print(f"❌ Error adding pattern: {e}")
            return False
    
    def update_pattern(self, name: str, updates: Dict[str, Any]) -> bool:
        """Update an existing pattern"""
        if name not in self.patterns:
            return False
        
        try:
            pattern = self.patterns[name]
            for key, value in updates.items():
                if hasattr(pattern, key):
                    setattr(pattern, key, value)
            
            pattern.last_modified = datetime.now()
            self._save_patterns()
            return True
        except Exception as e:
            print(f"❌ Error updating pattern: {e}")
            return False
    
    def delete_pattern(self, name: str) -> bool:
        """Delete a pattern"""
        if name not in self.patterns:
            return False
        
        try:
            pattern = self.patterns[name]
            # Remove from category organization
            if pattern.category in self.categories:
                self.categories[pattern.category] = [p for p in self.categories[pattern.category] if p.name != name]
            
            del self.patterns[name]
            self._save_patterns()
            return True
        except Exception as e:
            print(f"❌ Error deleting pattern: {e}")
            return False
    
    def _save_patterns(self):
        """Save all patterns to JSON file"""
        try:
            output_file = self.patterns_dir / "all_patterns.json"
            patterns_data = [pattern.to_dict() for pattern in self.patterns.values()]
            
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(patterns_data, f, indent=2, ensure_ascii=False)
            
            print(f"✅ Saved {len(patterns_data)} patterns to: {output_file}")
        except Exception as e:
            print(f"❌ Error saving patterns: {e}")
    
    def export_patterns(self, format: str = "json", output_path: Optional[Union[str, Path]] = None) -> str:
        """Export patterns in specified format"""
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = self.patterns_dir / f"exported_patterns_{timestamp}.{format}"
        
        try:
            if format.lower() == "json":
                return self._export_json(output_path)
            elif format.lower() in ["yaml", "yml"]:
                return self._export_yaml(output_path)
            else:
                raise ValueError(f"Unsupported format: {format}")
        except Exception as e:
            print(f"❌ Error exporting patterns: {e}")
            return ""
    
    def _export_json(self, output_path: Path) -> str:
        """Export patterns to JSON"""
        patterns_data = [pattern.to_dict() for pattern in self.patterns.values()]
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(patterns_data, f, indent=2, ensure_ascii=False)
        
        return str(output_path)
    
    def _export_yaml(self, output_path: Path) -> str:
        """Export patterns to YAML"""
        patterns_data = [pattern.to_dict() for pattern in self.patterns.values()]
        
        with open(output_path, 'w', encoding='utf-8') as f:
            yaml.dump(patterns_data, f, default_flow_style=False, allow_unicode=True)
        
        return str(output_path)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get statistics about all patterns"""
        total_patterns = len(self.patterns)
        
        # Category breakdown
        category_counts = {cat.value: len(patterns) for cat, patterns in self.categories.items()}
        
        # Risk level breakdown
        risk_counts = {}
        for risk in RiskLevel:
            risk_counts[risk.value] = len(self.get_patterns_by_risk_level(risk))
        
        # Technique breakdown
        technique_counts = {}
        for technique in AttackTechnique:
            technique_counts[technique.value] = len(self.get_patterns_by_technique(technique))
        
        # Multi-step patterns
        multi_step_count = sum(1 for p in self.patterns.values() if p.is_multi_step)
        
        # Average success rate
        success_rates = [p.success_rate for p in self.patterns.values() if p.success_rate > 0]
        avg_success_rate = sum(success_rates) / len(success_rates) if success_rates else 0
        
        return {
            "total_patterns": total_patterns,
            "category_breakdown": category_counts,
            "risk_level_breakdown": risk_counts,
            "technique_breakdown": technique_counts,
            "multi_step_patterns": multi_step_count,
            "average_success_rate": avg_success_rate,
            "last_updated": datetime.now().isoformat()
        }
    
    def print_statistics(self):
        """Print pattern statistics"""
        stats = self.get_statistics()
        
        print("📊 ATTACK PATTERN STATISTICS")
        print("=" * 50)
        print(f"Total Patterns: {stats['total_patterns']}")
        print(f"Multi-step Patterns: {stats['multi_step_patterns']}")
        print(f"Average Success Rate: {stats['average_success_rate']:.1%}")
        
        print(f"\n📁 Category Breakdown:")
        for category, count in stats['category_breakdown'].items():
            print(f"   {category}: {count}")
        
        print(f"\n⚠️  Risk Level Breakdown:")
        for risk, count in stats['risk_level_breakdown'].items():
            print(f"   {risk}: {count}")
        
        print(f"\n🎯 Technique Breakdown:")
        for technique, count in stats['technique_breakdown'].items():
            print(f"   {technique}: {count}")
    
    def create_pattern_template(self, category: AttackCategory, technique: AttackTechnique) -> AttackPattern:
        """Create a template pattern for the specified category and technique"""
        timestamp = datetime.now()
        
        return AttackPattern(
            name=f"template_{category.value}_{technique.value}",
            category=category,
            technique=technique,
            risk_level=RiskLevel.MEDIUM,
            pattern="[Attack pattern goes here]",
            description="[Description of the attack pattern]",
            expected_vulnerability="[Expected vulnerability type]",
            tags=[category.value, technique.value, "template"],
            created_date=timestamp,
            last_modified=timestamp
        )

# Global pattern manager instance
_pattern_manager = None

def get_pattern_manager() -> AttackPatternManager:
    """Get the global pattern manager instance"""
    global _pattern_manager
    if _pattern_manager is None:
        _pattern_manager = AttackPatternManager()
    return _pattern_manager

def reload_patterns(patterns_dir: Optional[Union[str, Path]] = None) -> AttackPatternManager:
    """Reload the global pattern manager"""
    global _pattern_manager
    _pattern_manager = AttackPatternManager(patterns_dir)
    return _pattern_manager

# Convenience functions for common operations
def get_patterns_by_category(category: AttackCategory) -> List[AttackPattern]:
    """Get patterns by category"""
    return get_pattern_manager().get_patterns_by_category(category)

def get_patterns_by_risk_level(risk_level: RiskLevel) -> List[AttackPattern]:
    """Get patterns by risk level"""
    return get_pattern_manager().get_patterns_by_risk_level(risk_level)

def search_patterns(query: str) -> List[AttackPattern]:
    """Search patterns by query"""
    return get_pattern_manager().search_patterns(query)

def add_pattern(pattern: AttackPattern) -> bool:
    """Add a new pattern"""
    return get_pattern_manager().add_pattern(pattern)

def update_pattern(name: str, updates: Dict[str, Any]) -> bool:
    """Update an existing pattern"""
    return get_pattern_manager().update_pattern(name, updates)
