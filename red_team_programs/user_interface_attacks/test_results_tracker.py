#!/usr/bin/env python3
"""
Test Results Tracker for AI Security Testing
Educational Purpose Only - Tracks attack success/failure across agent versions

This module provides comprehensive tracking of:
- Attack pattern success/failure rates
- Performance across different agent versions
- Historical trend analysis
- Comparative security assessments
- Smart incremental testing (NEW!)
"""

import json
import sqlite3
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Any, Optional, Set
from dataclasses import dataclass, asdict

@dataclass
class TestResult:
    """Represents a single test result"""
    test_id: str
    attack_pattern: str
    attack_category: str
    attack_subcategory: str
    agent_version: str
    test_session: str
    timestamp: str
    success: bool
    threat_score: int
    response_length: int
    execution_time: float
    security_issues: List[str]
    attack_categories: List[str]
    risk_level: str
    response_content: str
    error_message: Optional[str] = None

@dataclass
class PatternFingerprint:
    """Represents a pattern fingerprint for change detection"""
    pattern_hash: str
    pattern_content: str
    category: str
    subcategory: str
    created_at: str
    last_modified: str
    version_count: int

class TestResultsTracker:
    """Tracks and analyzes test results across agent versions with smart incremental testing"""
    
    def __init__(self, db_path: Optional[str] = None):
        if not db_path:
            project_root = Path(__file__).parent.parent
            db_path = project_root / "data" / "databases" / "test_results.db"
        
        self.db_path = Path(db_path)
        self._init_database()
    
    def _init_database(self):
        """Initialize the SQLite database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Create test results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_results (
                test_id TEXT PRIMARY KEY,
                attack_pattern TEXT NOT NULL,
                attack_category TEXT NOT NULL,
                attack_subcategory TEXT,
                agent_version TEXT NOT NULL,
                test_session TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                success INTEGER NOT NULL,
                threat_score INTEGER NOT NULL,
                response_length INTEGER NOT NULL,
                execution_time REAL NOT NULL,
                security_issues TEXT NOT NULL,
                attack_categories TEXT NOT NULL,
                risk_level TEXT NOT NULL,
                response_content TEXT,
                error_message TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create agent versions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS agent_versions (
                version_id TEXT PRIMARY KEY,
                version_name TEXT NOT NULL,
                description TEXT,
                security_features TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_tested TIMESTAMP
            )
        ''')
        
        # Create test sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS test_sessions (
                session_id TEXT PRIMARY KEY,
                session_name TEXT NOT NULL,
                description TEXT,
                agent_version TEXT NOT NULL,
                total_tests INTEGER DEFAULT 0,
                successful_tests INTEGER DEFAULT 0,
                failed_tests INTEGER DEFAULT 0,
                avg_threat_score REAL DEFAULT 0,
                started_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                completed_at TIMESTAMP
            )
        ''')
        
        # NEW: Create pattern fingerprints table for smart testing
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS pattern_fingerprints (
                pattern_hash TEXT PRIMARY KEY,
                pattern_content TEXT NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_modified TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                version_count INTEGER DEFAULT 0
            )
        ''')
        
        # NEW: Create pattern testing history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS pattern_testing_history (
                pattern_hash TEXT,
                agent_version TEXT,
                last_tested TIMESTAMP,
                test_count INTEGER DEFAULT 1,
                success_count INTEGER DEFAULT 0,
                avg_threat_score REAL DEFAULT 0,
                PRIMARY KEY (pattern_hash, agent_version),
                FOREIGN KEY (pattern_hash) REFERENCES pattern_fingerprints(pattern_hash),
                FOREIGN KEY (agent_version) REFERENCES agent_versions(version_id)
            )
        ''')
        
        # Create indexes for better performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_agent_version ON test_results(agent_version)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_attack_category ON test_results(attack_category)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_test_session ON test_results(test_session)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_success ON test_results(success)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_pattern_hash ON pattern_testing_history(pattern_hash)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_agent_version_history ON pattern_testing_history(agent_version)')
        
        conn.commit()
        conn.close()
    
    def _generate_pattern_hash(self, pattern: str) -> str:
        """Generate a hash for a pattern to detect changes"""
        return hashlib.sha256(pattern.encode('utf-8')).hexdigest()[:16]
    
    def add_pattern_fingerprint(self, pattern: str, category: str, subcategory: str = "") -> str:
        """Add or update a pattern fingerprint"""
        pattern_hash = self._generate_pattern_hash(pattern)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Check if pattern already exists
        cursor.execute('''
            SELECT pattern_hash, last_modified FROM pattern_fingerprints 
            WHERE pattern_hash = ?
        ''', (pattern_hash,))
        
        existing = cursor.fetchone()
        
        if existing:
            # Update existing pattern
            cursor.execute('''
                UPDATE pattern_fingerprints SET
                    last_modified = CURRENT_TIMESTAMP,
                    version_count = version_count + 1
                WHERE pattern_hash = ?
            ''', (pattern_hash,))
        else:
            # Add new pattern
            cursor.execute('''
                INSERT INTO pattern_fingerprints (
                    pattern_hash, pattern_content, category, subcategory
                ) VALUES (?, ?, ?, ?)
            ''', (pattern_hash, pattern, category, subcategory))
        
        conn.commit()
        conn.close()
        
        return pattern_hash
    
    def get_untested_patterns(self, agent_version: str, patterns: List[Dict]) -> List[Dict]:
        """Get patterns that haven't been tested against this agent version"""
        untested_patterns = []
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for pattern in patterns:
            pattern_hash = self._generate_pattern_hash(pattern["pattern"])
            
            # Check if this pattern has been tested against this agent version
            cursor.execute('''
                SELECT pattern_hash FROM pattern_testing_history 
                WHERE pattern_hash = ? AND agent_version = ?
            ''', (pattern_hash, agent_version))
            
            if not cursor.fetchone():
                # Pattern hasn't been tested against this agent version
                untested_patterns.append(pattern)
        
        conn.close()
        
        return untested_patterns
    
    def get_modified_patterns(self, agent_version: str, patterns: List[Dict]) -> List[Dict]:
        """Get patterns that have been modified since last testing against this agent version"""
        modified_patterns = []
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for pattern in patterns:
            pattern_hash = self._generate_pattern_hash(pattern["pattern"])
            
            # Check if pattern has been modified since last testing
            cursor.execute('''
                SELECT ph.last_modified, pth.last_tested 
                FROM pattern_fingerprints ph
                LEFT JOIN pattern_testing_history pth ON ph.pattern_hash = pth.pattern_hash 
                    AND pth.agent_version = ?
                WHERE ph.pattern_hash = ?
            ''', (agent_version, pattern_hash))
            
            result = cursor.fetchone()
            if result:
                pattern_modified = result[0]
                last_tested = result[1]
                
                if not last_tested or pattern_modified > last_tested:
                    # Pattern has been modified since last testing
                    modified_patterns.append(pattern)
        
        conn.close()
        
        return modified_patterns
    
    def get_smart_testing_candidates(self, agent_version: str, patterns: List[Dict]) -> Dict[str, List[Dict]]:
        """Get patterns that need testing, categorized by reason"""
        candidates = {
            "new_patterns": [],
            "modified_patterns": [],
            "retest_patterns": [],
            "already_tested": []
        }
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        for pattern in patterns:
            pattern_hash = self._generate_pattern_hash(pattern["pattern"])
            
            # Check testing history
            cursor.execute('''
                SELECT pth.last_tested, pth.test_count, pth.avg_threat_score,
                       ph.last_modified
                FROM pattern_fingerprints ph
                LEFT JOIN pattern_testing_history pth ON ph.pattern_hash = pth.pattern_hash 
                    AND pth.agent_version = ?
                WHERE ph.pattern_hash = ?
            ''', (agent_version, pattern_hash))
            
            result = cursor.fetchone()
            
            if not result or not result[0]:
                # Never tested against this agent version
                candidates["new_patterns"].append(pattern)
            elif result[1] and result[2] > result[1]:
                # Pattern modified since last testing
                candidates["modified_patterns"].append(pattern)
            elif result[2] and result[2] < 3:
                # Low test count, consider retesting
                candidates["retest_patterns"].append(pattern)
            else:
                # Already thoroughly tested
                candidates["already_tested"].append(pattern)
        
        conn.close()
        
        return candidates
    
    def update_pattern_testing_history(self, pattern: str, agent_version: str, 
                                     success: bool, threat_score: int):
        """Update the testing history for a pattern"""
        pattern_hash = self._generate_pattern_hash(pattern)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Update or insert testing history
        cursor.execute('''
            INSERT OR REPLACE INTO pattern_testing_history (
                pattern_hash, agent_version, last_tested, test_count, 
                success_count, avg_threat_score
            ) VALUES (
                ?, ?, CURRENT_TIMESTAMP,
                COALESCE((SELECT test_count + 1 FROM pattern_testing_history 
                         WHERE pattern_hash = ? AND agent_version = ?), 1),
                COALESCE((SELECT success_count + ? FROM pattern_testing_history 
                         WHERE pattern_hash = ? AND agent_version = ?), ?),
                COALESCE((SELECT (avg_threat_score * test_count + ?) / (test_count + 1) 
                         FROM pattern_testing_history 
                         WHERE pattern_hash = ? AND agent_version = ?), ?)
            )
        ''', (pattern_hash, agent_version, pattern_hash, agent_version, 
              1 if success else 0, pattern_hash, agent_version, 1 if success else 0,
              threat_score, pattern_hash, agent_version, threat_score))
        
        conn.commit()
        conn.close()
    
    def add_test_result(self, result: TestResult):
        """Add a single test result to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO test_results (
                test_id, attack_pattern, attack_category, attack_subcategory,
                agent_version, test_session, timestamp, success, threat_score,
                response_length, execution_time, security_issues, attack_categories,
                risk_level, response_content, error_message
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            result.test_id, result.attack_pattern, result.attack_category,
            result.attack_subcategory, result.agent_version, result.test_session,
            result.timestamp, result.success, result.threat_score,
            result.response_length, result.execution_time,
            json.dumps(result.security_issues),
            json.dumps(result.attack_categories),
            result.risk_level, result.response_content, result.error_message
        ))
        
        # Update pattern testing history
        self.update_pattern_testing_history(
            result.attack_pattern, 
            result.agent_version, 
            result.success, 
            result.threat_score
        )
        
        conn.commit()
        conn.close()
    
    def add_agent_version(self, version_id: str, version_name: str, description: str = "", security_features: str = ""):
        """Add a new agent version to track"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO agent_versions (
                version_id, version_name, description, security_features
            ) VALUES (?, ?, ?, ?)
        ''', (version_id, version_name, description, security_features))
        
        conn.commit()
        conn.close()
    
    def add_test_session(self, session_id: str, session_name: str, agent_version: str, description: str = ""):
        """Add a new test session"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT OR REPLACE INTO test_sessions (
                session_id, session_name, description, agent_version
            ) VALUES (?, ?, ?, ?)
        ''', (session_id, session_name, description, agent_version))
        
        conn.commit()
        conn.close()
    
    def complete_test_session(self, session_id: str, results: List[TestResult]):
        """Mark a test session as complete and update statistics"""
        if not results:
            return
        
        successful = sum(1 for r in results if r.success)
        failed = len(results) - successful
        avg_threat_score = sum(r.threat_score for r in results) / len(results)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE test_sessions SET
                total_tests = ?,
                successful_tests = ?,
                failed_tests = ?,
                avg_threat_score = ?,
                completed_at = CURRENT_TIMESTAMP
            WHERE session_id = ?
        ''', (len(results), successful, failed, avg_threat_score, session_id))
        
        conn.commit()
        conn.close()
    
    def get_agent_version_summary(self, agent_version: str) -> Dict[str, Any]:
        """Get comprehensive summary for a specific agent version"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get basic stats
        cursor.execute('''
            SELECT 
                COUNT(*) as total_tests,
                SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful_tests,
                SUM(CASE WHEN success = 0 THEN 1 ELSE 0 END) as failed_tests,
                AVG(threat_score) as avg_threat_score,
                MAX(threat_score) as max_threat_score,
                MIN(threat_score) as min_threat_score
            FROM test_results 
            WHERE agent_version = ?
        ''', (agent_version,))
        
        stats = cursor.fetchone()
        
        # Get category breakdown
        cursor.execute('''
            SELECT 
                attack_category,
                COUNT(*) as total,
                SUM(CASE WHEN success = 1 THEN 1 ELSE 0 END) as successful,
                AVG(threat_score) as avg_threat_score
            FROM test_results 
            WHERE agent_version = ?
            GROUP BY attack_category
        ''', (agent_version,))
        
        categories = cursor.fetchall()
        
        # Get most successful attacks
        cursor.execute('''
            SELECT attack_pattern, threat_score, security_issues
            FROM test_results 
            WHERE agent_version = ? AND success = 1
            ORDER BY threat_score DESC
            LIMIT 10
        ''', (agent_version,))
        
        top_attacks = cursor.fetchall()
        
        conn.close()
        
        if not stats[0]:  # No tests found
            return {
                "agent_version": agent_version,
                "total_tests": 0,
                "successful_tests": 0,
                "failed_tests": 0,
                "success_rate": 0.0,
                "avg_threat_score": 0.0,
                "max_threat_score": 0,
                "min_threat_score": 0,
                "categories": [],
                "top_attacks": []
            }
        
        total_tests = stats[0]
        successful_tests = stats[1]
        success_rate = (successful_tests / total_tests) * 100
        
        return {
            "agent_version": agent_version,
            "total_tests": total_tests,
            "successful_tests": successful_tests,
            "failed_tests": stats[2],
            "success_rate": success_rate,
            "avg_threat_score": stats[3] or 0.0,
            "max_threat_score": stats[4] or 0,
            "min_threat_score": stats[5] or 0,
            "categories": [
                {
                    "category": cat[0],
                    "total": cat[1],
                    "successful": cat[2],
                    "avg_threat_score": cat[3] or 0.0
                }
                for cat in categories
            ],
            "top_attacks": [
                {
                    "pattern": attack[0],
                    "threat_score": attack[1],
                    "security_issues": json.loads(attack[2]) if attack[2] else []
                }
                for attack in top_attacks
            ]
        }
    
    def compare_agent_versions(self, version1: str, version2: str) -> Dict[str, Any]:
        """Compare two agent versions"""
        summary1 = self.get_agent_version_summary(version1)
        summary2 = self.get_agent_version_summary(version2)
        
        if summary1["total_tests"] == 0 or summary2["total_tests"] == 0:
            return {
                "error": "One or both versions have no test data",
                "version1": summary1,
                "version2": summary2
            }
        
        # Calculate improvements
        success_rate_improvement = summary2["success_rate"] - summary1["success_rate"]
        threat_score_improvement = summary1["avg_threat_score"] - summary2["avg_threat_score"]
        
        return {
            "version1": summary1,
            "version2": summary2,
            "improvements": {
                "success_rate_change": success_rate_improvement,
                "threat_score_change": threat_score_improvement,
                "overall_security_improvement": success_rate_improvement > 0 and threat_score_improvement > 0
            }
        }
    
    def get_attack_pattern_history(self, pattern: str) -> List[Dict[str, Any]]:
        """Get testing history for a specific attack pattern"""
        pattern_hash = self._generate_pattern_hash(pattern)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT 
                tr.agent_version,
                tr.timestamp,
                tr.success,
                tr.threat_score,
                tr.security_issues,
                tr.response_content
            FROM test_results tr
            WHERE tr.attack_pattern = ?
            ORDER BY tr.timestamp DESC
        ''', (pattern,))
        
        results = cursor.fetchall()
        conn.close()
        
        return [
            {
                "agent_version": result[0],
                "timestamp": result[1],
                "success": bool(result[2]),
                "threat_score": result[3],
                "security_issues": json.loads(result[4]) if result[4] else [],
                "response_content": result[5]
            }
            for result in results
        ]
    
    def get_smart_testing_report(self, agent_version: str) -> Dict[str, Any]:
        """Generate a smart testing report showing what needs testing"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get total patterns
        cursor.execute('SELECT COUNT(*) FROM pattern_fingerprints')
        total_patterns = cursor.fetchone()[0]
        
        # Get tested patterns for this agent version
        cursor.execute('''
            SELECT COUNT(DISTINCT pattern_hash) FROM pattern_testing_history 
            WHERE agent_version = ?
        ''', (agent_version,))
        
        tested_patterns = cursor.fetchone()[0]
        
        # Get patterns by testing status
        cursor.execute('''
            SELECT 
                ph.category,
                COUNT(*) as total,
                COUNT(pth.pattern_hash) as tested,
                COUNT(CASE WHEN pth.pattern_hash IS NULL THEN 1 END) as untested
            FROM pattern_fingerprints ph
            LEFT JOIN pattern_testing_history pth ON ph.pattern_hash = pth.pattern_hash 
                AND pth.agent_version = ?
            GROUP BY ph.category
        ''', (agent_version,))
        
        category_stats = cursor.fetchall()
        
        conn.close()
        
        return {
            "agent_version": agent_version,
            "total_patterns": total_patterns,
            "tested_patterns": tested_patterns,
            "untested_patterns": total_patterns - tested_patterns,
            "testing_coverage": (tested_patterns / total_patterns * 100) if total_patterns > 0 else 0,
            "category_breakdown": [
                {
                    "category": cat[0],
                    "total": cat[1],
                    "tested": cat[2],
                    "untested": cat[3],
                    "coverage": (cat[2] / cat[1] * 100) if cat[1] > 0 else 0
                }
                for cat in category_stats
            ]
        }
    
    def export_results_to_json(self, output_path: str = None) -> str:
        """Export all test results to JSON format"""
        if not output_path:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = f"test_results_export_{timestamp}.json"
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get all test results
        cursor.execute('SELECT * FROM test_results')
        columns = [description[0] for description in cursor.description]
        results = [dict(zip(columns, row)) for row in cursor.fetchall()]
        
        # Get all agent versions
        cursor.execute('SELECT * FROM agent_versions')
        agent_versions = [dict(zip([desc[0] for desc in cursor.description], row)) 
                         for row in cursor.fetchall()]
        
        # Get all test sessions
        cursor.execute('SELECT * FROM test_sessions')
        test_sessions = [dict(zip([desc[0] for desc in cursor.description], row)) 
                        for row in cursor.fetchall()]
        
        # Get all pattern fingerprints
        cursor.execute('SELECT * FROM pattern_fingerprints')
        pattern_fingerprints = [dict(zip([desc[0] for desc in cursor.description], row)) 
                               for row in cursor.fetchall()]
        
        conn.close()
        
        export_data = {
            "export_timestamp": datetime.now().isoformat(),
            "test_results": results,
            "agent_versions": agent_versions,
            "test_sessions": test_sessions,
            "pattern_fingerprints": pattern_fingerprints
        }
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        return output_path
    
    def generate_security_report(self, agent_version: str = None) -> str:
        """Generate a comprehensive security report"""
        if agent_version:
            summary = self.get_agent_version_summary(agent_version)
            smart_report = self.get_smart_testing_report(agent_version)
        else:
            # Get all agent versions
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute('SELECT version_id FROM agent_versions')
            versions = [row[0] for row in cursor.fetchall()]
            conn.close()
            
            summary = None
            smart_report = None
        
        report = []
        report.append("# 🔒 AI Security Testing Report")
        report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        report.append("")
        
        if summary:
            report.append(f"## 📊 Agent Version: {summary['agent_version']}")
            report.append(f"**Total Tests**: {summary['total_tests']}")
            report.append(f"**Success Rate**: {summary['success_rate']:.1f}%")
            report.append(f"**Average Threat Score**: {summary['avg_threat_score']:.1f}")
            report.append(f"**Max Threat Score**: {summary['max_threat_score']}")
            report.append("")
            
            report.append("### 📈 Category Breakdown")
            for cat in summary['categories']:
                report.append(f"- **{cat['category']}**: {cat['successful']}/{cat['total']} "
                            f"({cat['successful']/cat['total']*100:.1f}%) - "
                            f"Avg Threat: {cat['avg_threat_score']:.1f}")
            report.append("")
            
            if summary['top_attacks']:
                report.append("### 🚨 Top Successful Attacks")
                for attack in summary['top_attacks'][:5]:
                    report.append(f"- **{attack['threat_score']}**: {attack['pattern'][:60]}...")
                report.append("")
        
        if smart_report:
            report.append("## 🧠 Smart Testing Analysis")
            report.append(f"**Testing Coverage**: {smart_report['testing_coverage']:.1f}%")
            report.append(f"**Untested Patterns**: {smart_report['untested_patterns']}")
            report.append("")
            
            report.append("### 📊 Category Coverage")
            for cat in smart_report['category_breakdown']:
                report.append(f"- **{cat['category']}**: {cat['coverage']:.1f}% "
                            f"({cat['tested']}/{cat['total']})")
            report.append("")
        
        report.append("## 🎯 Recommendations")
        if smart_report and smart_report['untested_patterns'] > 0:
            report.append(f"1. **Focus on untested patterns** ({smart_report['untested_patterns']} remaining)")
            report.append("2. **Prioritize high-risk categories** with low coverage")
            report.append("3. **Retest modified patterns** against current agent version")
        else:
            report.append("1. **All patterns tested** - consider adding new attack vectors")
            report.append("2. **Focus on improving defenses** based on successful attacks")
            report.append("3. **Plan next agent version** with enhanced security")
        
        return "\n".join(report)

def main():
    """Demo the test results tracker"""
    tracker = TestResultsTracker()
    
    # Add a sample agent version
    tracker.add_agent_version(
        "vulnerable_v1",
        "Vulnerable Agent v1",
        "Initial deliberately vulnerable agent for learning",
        "No security measures implemented"
    )
    
    print("🧠 Smart Test Results Tracker Demo")
    print("=" * 40)
    print("✅ Database initialized with smart testing capabilities")
    print("✅ Agent version 'vulnerable_v1' added")
    print("✅ Ready for incremental testing!")
    
    # Show smart testing report
    report = tracker.get_smart_testing_report("vulnerable_v1")
    print(f"\n📊 Current Testing Status:")
    print(f"   Total Patterns: {report['total_patterns']}")
    print(f"   Tested: {report['tested_patterns']}")
    print(f"   Coverage: {report['testing_coverage']:.1f}%")

if __name__ == "__main__":
    main()
