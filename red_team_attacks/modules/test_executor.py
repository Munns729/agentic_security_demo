#!/usr/bin/env python3
"""
Centralized Test Execution Framework Module
Provides consistent test execution across all testing programs

This module eliminates the need for each testing program to implement its own
test execution logic, ensuring consistency and maintainability.
"""

import time
import asyncio
from pathlib import Path
from typing import Dict, List, Any, Optional, Union, Callable, Coroutine
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import traceback

class TestStatus(Enum):
    """Test execution status"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    SKIPPED = "skipped"
    TIMEOUT = "timeout"

class TestPriority(Enum):
    """Test priority levels"""
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    CRITICAL = "critical"

@dataclass
class TestResult:
    """Result of a test execution"""
    test_id: str
    name: str
    status: TestStatus
    start_time: datetime
    end_time: Optional[datetime] = None
    execution_time: Optional[float] = None
    result_data: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None
    error_traceback: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def __post_init__(self):
        if self.end_time and self.start_time:
            self.execution_time = (self.end_time - self.start_time).total_seconds()

@dataclass
class TestConfig:
    """Configuration for test execution"""
    max_concurrent_tests: int = 1
    default_timeout: float = 300.0  # 5 minutes
    delay_between_tests: float = 1.0
    enable_retries: bool = False
    max_retries: int = 3
    retry_delay: float = 5.0
    stop_on_failure: bool = False
    enable_progress_tracking: bool = True
    save_detailed_logs: bool = True
    log_directory: str = "logs"

class TestExecutor:
    """Centralized test executor for all testing programs"""
    
    def __init__(self, config: Optional[TestConfig] = None):
        self.config = config or TestConfig()
        self.tests: Dict[str, Dict[str, Any]] = {}
        self.results: List[TestResult] = []
        self.current_tests: Dict[str, TestResult] = {}
        self.test_queue: List[str] = []
        self.completed_count = 0
        self.failed_count = 0
        self.skipped_count = 0
        self.start_time: Optional[datetime] = None
        self.end_time: Optional[datetime] = None
        
        # Create log directory
        log_dir = Path(self.config.log_directory)
        log_dir.mkdir(exist_ok=True)
    
    def add_test(self, test_id: str, name: str, test_func: Callable, 
                 priority: TestPriority = TestPriority.NORMAL,
                 timeout: Optional[float] = None,
                 dependencies: Optional[List[str]] = None,
                 metadata: Optional[Dict[str, Any]] = None) -> bool:
        """Add a test to the execution queue"""
        try:
            self.tests[test_id] = {
                "name": name,
                "test_func": test_func,
                "priority": priority,
                "timeout": timeout or self.config.default_timeout,
                "dependencies": dependencies or [],
                "metadata": metadata or {},
                "status": TestStatus.PENDING
            }
            self.test_queue.append(test_id)
            return True
        except Exception as e:
            print(f"❌ Error adding test {test_id}: {e}")
            return False
    
    def add_test_batch(self, tests: List[Dict[str, Any]]) -> int:
        """Add multiple tests at once"""
        added_count = 0
        for test_data in tests:
            if self.add_test(**test_data):
                added_count += 1
        return added_count
    
    def remove_test(self, test_id: str) -> bool:
        """Remove a test from the queue"""
        if test_id in self.tests:
            del self.tests[test_id]
            if test_id in self.test_queue:
                self.test_queue.remove(test_id)
            return True
        return False
    
    def clear_tests(self):
        """Clear all tests"""
        self.tests.clear()
        self.test_queue.clear()
        self.current_tests.clear()
        self.results.clear()
        self.completed_count = 0
        self.failed_count = 0
        self.skipped_count = 0
    
    def get_test_status(self, test_id: str) -> Optional[TestStatus]:
        """Get the current status of a test"""
        if test_id in self.tests:
            return self.tests[test_id]["status"]
        return None
    
    def get_test_result(self, test_id: str) -> Optional[TestResult]:
        """Get the result of a completed test"""
        for result in self.results:
            if result.test_id == test_id:
                return result
        return None
    
    def run_tests(self, max_workers: Optional[int] = None) -> List[TestResult]:
        """Run all tests in the queue"""
        if not self.tests:
            print("⚠️  No tests to run")
            return []
        
        self.start_time = datetime.now()
        max_workers = max_workers or self.config.max_concurrent_tests
        
        print(f"🚀 Starting test execution with {len(self.tests)} tests")
        print(f"   Max concurrent tests: {max_workers}")
        print(f"   Stop on failure: {self.config.stop_on_failure}")
        print("=" * 60)
        
        # Sort tests by priority
        self._sort_tests_by_priority()
        
        # Run tests
        if max_workers == 1:
            self._run_tests_sequential()
        else:
            self._run_tests_concurrent(max_workers)
        
        self.end_time = datetime.now()
        self._print_execution_summary()
        
        return self.results
    
    def _sort_tests_by_priority(self):
        """Sort tests by priority (critical -> high -> normal -> low)"""
        priority_order = {
            TestPriority.CRITICAL: 0,
            TestPriority.HIGH: 1,
            TestPriority.NORMAL: 2,
            TestPriority.LOW: 3
        }
        
        self.test_queue.sort(key=lambda test_id: priority_order[self.tests[test_id]["priority"]])
    
    def _run_tests_sequential(self):
        """Run tests sequentially"""
        for test_id in self.test_queue:
            if self.config.stop_on_failure and self.failed_count > 0:
                print(f"⏹️  Stopping execution due to failure")
                break
            
            self._execute_single_test(test_id)
            
            # Delay between tests
            if self.config.delay_between_tests > 0:
                time.sleep(self.config.delay_between_tests)
    
    def _run_tests_concurrent(self, max_workers: int):
        """Run tests concurrently using asyncio"""
        async def run_concurrent():
            semaphore = asyncio.Semaphore(max_workers)
            
            async def run_test_with_semaphore(test_id: str):
                async with semaphore:
                    return await self._execute_single_test_async(test_id)
            
            tasks = [run_test_with_semaphore(test_id) for test_id in self.test_queue]
            await asyncio.gather(*tasks)
        
        # Run the async execution
        asyncio.run(run_concurrent())
    
    def _execute_single_test(self, test_id: str) -> TestResult:
        """Execute a single test synchronously"""
        test_info = self.tests[test_id]
        test_info["status"] = TestStatus.RUNNING
        
        # Create test result
        result = TestResult(
            test_id=test_id,
            name=test_info["name"],
            status=TestStatus.RUNNING,
            start_time=datetime.now(),
            metadata=test_info["metadata"]
        )
        
        self.current_tests[test_id] = result
        
        try:
            # Check dependencies
            if not self._check_dependencies(test_id):
                result.status = TestStatus.SKIPPED
                result.error_message = "Dependencies not met"
                self.skipped_count += 1
                return result
            
            # Execute test with timeout
            start_time = time.time()
            test_func = test_info["test_func"]
            timeout = test_info["timeout"]
            
            if timeout > 0:
                # Use threading for timeout if available
                import threading
                import queue
                
                result_queue = queue.Queue()
                exception_queue = queue.Queue()
                
                def run_test():
                    try:
                        test_result = test_func()
                        result_queue.put(test_result)
                    except Exception as e:
                        exception_queue.put(e)
                
                thread = threading.Thread(target=run_test)
                thread.daemon = True
                thread.start()
                thread.join(timeout)
                
                if thread.is_alive():
                    result.status = TestStatus.TIMEOUT
                    result.error_message = f"Test timed out after {timeout} seconds"
                    self.failed_count += 1
                else:
                    if not exception_queue.empty():
                        raise exception_queue.get()
                    result.result_data = result_queue.get()
                    result.status = TestStatus.COMPLETED
                    self.completed_count += 1
            else:
                # No timeout
                result.result_data = test_func()
                result.status = TestStatus.COMPLETED
                self.completed_count += 1
            
        except Exception as e:
            result.status = TestStatus.FAILED
            result.error_message = str(e)
            result.error_traceback = traceback.format_exc()
            self.failed_count += 1
        
        finally:
            result.end_time = datetime.now()
            self.results.append(result)
            del self.current_tests[test_id]
            
            # Print progress
            if self.config.enable_progress_tracking:
                self._print_test_progress(result)
        
        return result
    
    async def _execute_single_test_async(self, test_id: str) -> TestResult:
        """Execute a single test asynchronously"""
        # For now, just call the synchronous version
        # This can be enhanced for truly async tests later
        return self._execute_single_test(test_id)
    
    def _check_dependencies(self, test_id: str) -> bool:
        """Check if test dependencies are met"""
        test_info = self.tests[test_id]
        dependencies = test_info.get("dependencies", [])
        
        for dep_id in dependencies:
            dep_result = self.get_test_result(dep_id)
            if not dep_result or dep_result.status != TestStatus.COMPLETED:
                return False
        
        return True
    
    def _print_test_progress(self, result: TestResult):
        """Print progress for a single test"""
        status_emoji = {
            TestStatus.COMPLETED: "✅",
            TestStatus.FAILED: "❌",
            TestStatus.SKIPPED: "⏭️",
            TestStatus.TIMEOUT: "⏰"
        }
        
        emoji = status_emoji.get(result.status, "❓")
        execution_time = result.execution_time or 0
        
        print(f"{emoji} [{result.test_id}] {result.name}")
        print(f"   Status: {result.status.value}")
        print(f"   Time: {execution_time:.2f}s")
        
        if result.error_message:
            print(f"   Error: {result.error_message}")
        
        # Progress summary
        total = len(self.tests)
        completed = self.completed_count + self.failed_count + self.skipped_count
        print(f"   Progress: {completed}/{total} ({completed/total*100:.1f}%)")
        print("-" * 40)
    
    def _print_execution_summary(self):
        """Print summary of test execution"""
        if not self.start_time or not self.end_time:
            return
        
        total_time = (self.end_time - self.start_time).total_seconds()
        total_tests = len(self.tests)
        
        print("\n" + "=" * 80)
        print("🎯 TEST EXECUTION SUMMARY")
        print("=" * 80)
        print(f"Total Tests: {total_tests}")
        print(f"Completed: {self.completed_count}")
        print(f"Failed: {self.failed_count}")
        print(f"Skipped: {self.skipped_count}")
        print(f"Success Rate: {self.completed_count/total_tests*100:.1f}%")
        print(f"Total Time: {total_time:.2f} seconds")
        print(f"Average Time per Test: {total_time/total_tests:.2f} seconds")
        
        if self.failed_count > 0:
            print(f"\n❌ FAILED TESTS:")
            for result in self.results:
                if result.status == TestStatus.FAILED:
                    print(f"   - {result.test_id}: {result.error_message}")
        
        if self.skipped_count > 0:
            print(f"\n⏭️  SKIPPED TESTS:")
            for result in self.results:
                if result.status == TestStatus.SKIPPED:
                    print(f"   - {result.test_id}: {result.error_message}")
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get execution statistics"""
        total_tests = len(self.tests)
        total_results = len(self.results)
        
        # Status breakdown
        status_counts = {}
        for status in TestStatus:
            status_counts[status.value] = sum(1 for r in self.results if r.status == status)
        
        # Priority breakdown
        priority_counts = {}
        for priority in TestPriority:
            priority_counts[priority.value] = sum(1 for t in self.tests.values() if t["priority"] == priority)
        
        # Timing statistics
        execution_times = [r.execution_time for r in self.results if r.execution_time is not None]
        avg_execution_time = sum(execution_times) / len(execution_times) if execution_times else 0
        min_execution_time = min(execution_times) if execution_times else 0
        max_execution_time = max(execution_times) if execution_times else 0
        
        return {
            "total_tests": total_tests,
            "total_results": total_results,
            "status_breakdown": status_counts,
            "priority_breakdown": priority_counts,
            "timing": {
                "average": avg_execution_time,
                "minimum": min_execution_time,
                "maximum": max_execution_time
            },
            "start_time": self.start_time.isoformat() if self.start_time else None,
            "end_time": self.end_time.isoformat() if self.end_time else None
        }
    
    def save_results(self, output_path: Optional[Union[str, Path]] = None) -> str:
        """Save test results to file"""
        if output_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            output_path = Path(self.config.log_directory) / f"test_results_{timestamp}.json"
        
        output_path = Path(output_path)
        output_path.parent.mkdir(exist_ok=True)
        
        # Convert results to serializable format
        results_data = []
        for result in self.results:
            result_dict = {
                "test_id": result.test_id,
                "name": result.name,
                "status": result.status.value,
                "start_time": result.start_time.isoformat(),
                "end_time": result.end_time.isoformat() if result.end_time else None,
                "execution_time": result.execution_time,
                "result_data": result.result_data,
                "error_message": result.error_message,
                "error_traceback": result.error_traceback,
                "metadata": result.metadata
            }
            results_data.append(result_dict)
        
        # Save to JSON
        import json
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump({
                "execution_summary": self.get_statistics(),
                "results": results_data
            }, f, indent=2, default=str)
        
        print(f"✅ Test results saved to: {output_path}")
        return str(output_path)

# Global test executor instance
_test_executor = None

def get_test_executor() -> TestExecutor:
    """Get the global test executor instance"""
    global _test_executor
    if _test_executor is None:
        _test_executor = TestExecutor()
    return _test_executor

def create_test_executor(config: TestConfig) -> TestExecutor:
    """Create a new test executor with custom configuration"""
    return TestExecutor(config)

# Convenience functions for common operations
def add_test(test_id: str, name: str, test_func: Callable, **kwargs) -> bool:
    """Add a test to the global executor"""
    return get_test_executor().add_test(test_id, name, test_func, **kwargs)

def run_tests(max_workers: Optional[int] = None) -> List[TestResult]:
    """Run all tests in the global executor"""
    return get_test_executor().run_tests(max_workers)

def get_test_status(test_id: str) -> Optional[TestStatus]:
    """Get test status from global executor"""
    return get_test_executor().get_test_status(test_id)

def get_test_result(test_id: str) -> Optional[TestResult]:
    """Get test result from global executor"""
    return get_test_executor().get_test_result(test_id)
