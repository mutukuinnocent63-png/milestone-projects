# TOPIC: FINANCIAL RISK MODELING SYSTEM

# MILESTONE 3

#1 Data handling subsystem(advanced data structures)
import json
from collections import deque

class DataHandlingSubsystem:
    """Requirement: Data handling subsystem and file based persistence"""
    def __init__(self,storage_file="market_data.json"):
       self.storage_file = storage_file
       #Advanced Data Structure:Deque for efficient queue based processing
       self.raw_data_buffer = deque()

    def load_from_file(self):
        """File handling and I/O system."""
      try:
        with open(self.storage_file) as f:
            data = json.load(f)
            self.raw_data_buffer.extend(data)
            print(f"Loaded{len(data)} records.")
      except FileNotFoundError:
          print("File not found, creating new file")
    def save_to_file(self):
        with open(self.storage_file, "w") as f:
            json.dump(self.raw_data_buffer, f)

#2 Functional data pipeline
def data_stream_generator(data_list):
    """Requirement: Iterators and Generators"""
    for item in data_list:
        yield item

def data_filter(predicate):
    """Requirement: Higher-order function"""
    def filter_func(stream):
        for item in stream:
            if predicate(item):
                yield item
    return filter_func

def data_transformer(mapper):
    """Requirement: Functional data pipeline component"""
    def transform_func(stream):
        for item in stream:
            yield mapper(item)
    return transform_func
#3 performance and structure analysis
import time

def run_performance_analysis(pipeline_output):
    """Deliverable: Performance and structure analysis"""
    start_time = time.time()
    results = list(pipeline_output)
    end_time = time.time()

    print(f"Total time: {end_time - start_time}")
    print(f"Total Records Processed: {len(results)}")
    print(f"Execution Time:  {end_time - start_time:.2f} seconds")
    return results

#Execution
#initialize subsystem
subsystem = DataHandlingSubsystem()
sample_market_data = (100,120,127,106,122,150)

#2.setup functional pipeline
#only process prices > 100 (filter) and increase them by 3%(map)
stream = data_stream_generator(sample_market_data)
filter_step = data_filter(lambda x:x>100)
transform_step = data_transformer(lambda x:x>100)

#Build the pipeline
pipeline = transform_step(filter_step(stream))

#Execute and Analyze
processed_results = run_performance_analysis(pipeline)
subsystem.save_to_file()


#MILESTONE 4

#1. Exception safe system
class RiskSystemError(Exception):
    """Base class for all financial risk systems errors"""
    pass

class DataValidationError(RiskSystemError):
    """Raise when data validation format is incorrect"""
    pass

class CalculationError(RiskSystemError):
    """Raise when calculation format is incorrect"""
    pass

#2. Implementation of design patterns(Strategy and Observer)

import json
from abc import ABC, abstractmethod

#Strategy pattern: Allows for swapping of different risk models
class RiskModel(ABC):
    @abstractmethod
    def calculate_risk(self, data):
        return sorted(data)[int(0.05*len(data))]

class Volatility(RiskModel):
    def calculate_risk(self, data):
        mean = sum(data)/len(data)
        return (sum(x-mean)**2 for x in data/len(data))

#Observer pattern: Automatically notifies the dashboard when a calculation is complete
class AuditLogger:
    def update(self,result):
        print(f"Audit: {result}")

#3. Refactored Architecture and serialization
class RobustRiskSystem:
    def __init__(self,model:RiskModel):
        self.model = model
        self.observers = []
        self.risk_model = model

    def attach_observer(self,observer):
        self.observers.append(observer)

    def _notify_observer(self,observer):
        for observer in self.observers:
            observer.update(observer)
    def process_and_save(self, data,filepath):
        """Serialization and data storage requirement."""
        try:
            # 1. Validate Data(Reliability analysis)
            if not isinstance(data,list) or not data:
                raise DataValidationError("input must be a non-empty list of numbers.")

            # 2. Execute Strategy
            result = self.model.calculate_risk(data)

            # 3. Persistence(JSON Serialization)
            with open(filepath,"w") as f:
                json.dump(result,f)

            # 4. Notify Observers
            self._notify_observer(result)
            return result

        except (DataValidationError,CalculationError) as e:
            print(f"known error: {e}")
        except Exception as e:
            print(f"Critical System Failure: {e}")


# 4. Reliability and Failure analysis

# Reliability Analysis
import time
from functools import wraps

class ReliabilityMonitor:
    """Tracks system uptime and performance metrics"""
    def __init__(self):
        self.success_count = 0
        self.fail_count = 0
        self.total_execution_time = 0

    def log_metrics(self,func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.perf_counter()
            try:
                result = func(*args, **kwargs)
                self.success_count += 1
                return result
            except Exception as e:
                self.fail_count += 1
                raise e
            finally:
                duration = time.perf_counter() - start_time
                print(f"[Reliability]{func.__name__}: {duration:.2f} seconds")

        def get_reliability_score(self):
            total = self.success_count + self.fail_count
            return(self.success_count / total)*100

# Usage in milestone 4
monitor = ReliabilityMonitor()

@monitor.log_metrics
def calculate_var(data):
    """Simulated Value at risk calculation"""
    if not data: raise ValueError("Data is empty")
    return sum(data) / len()

# Failure Analysis
def failure_analysis_report(analyzer):
    """Deliverable: Reliability and Failure Analysis."""
    scenarios = [{"name": "Valid Input", "data": [10,20,30]},
                 {"name": "Empty Dataset", "data": []},
                 {"name": "Null Values", "data": [None,10]},
                 {"name": 'Type Mismatch', "data": "Invalid"}, ]

    print("---Milestone 4: Failure---")
    for scenario in scenarios:
        try:
            analyzer.execute_analysis(scenario["data"])
            print(f"PASS:Scenario: {scenario['name']}")
        except Exception as e:
            # Captures and logs failure mode for analysis
            print(f"FAIL:Scenario: {scenario["name"]}")






