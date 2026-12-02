#!/usr/bin/env python3

from typing import Any
from abc import abstractmethod, ABC


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.storage: list[str] = []
        self.rank = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        output_tuple = (self.rank, self.storage.pop(0))
        self.rank += 1
        return output_tuple


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        return (isinstance(data, (int, float)) or isinstance(data, list)
                and all(isinstance(x, (int, float)) for x in data))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if isinstance(data, (int, float)):
            self.storage.append(str(data))
        elif (isinstance(data, list) and
                all(isinstance(num, (int, float)) for num in data)):
            for num in data:
                self.storage.append(str(num))
        else:
            raise Exception("Improper numeric data")


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return (len(data) == 2 and
                    all(isinstance(k, str) and isinstance(v, str)
                        for k, v in data.items()))
        if isinstance(data, list):
            return all(isinstance(dic, dict) and len(dic) == 2
                       and all(isinstance(k, str) and isinstance(v, str)
                               for k, v in dic.items()) for dic in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if (isinstance(data, dict) and len(data) == 2 and
            all(isinstance(k, str) and isinstance(v, str)
                for k, v in data.items())):
            values = [value for value in data.values()]
            self.storage.append(values[0] + ": " + values[1])
        elif (isinstance(data, list) and
              all(isinstance(dic, dict) and len(dic) == 2 and
                  all(isinstance(k, str) and isinstance(v, str)
                      for k, v in dic.items()) for dic in data)):
            for dic in data:
                values = [value for value in dic.values()]
                self.storage.append(values[0] + ": " + values[1])
        else:
            raise Exception("Improper dictionary data")


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        return (isinstance(data, str) or isinstance(data, list)
                and all(isinstance(x, str) for x in data))

    def ingest(self, data: str | list[str]) -> None:
        if isinstance(data, str):
            self.storage.append(data)
        elif isinstance(data, list) and all(isinstance(x, str)
                                            for x in data):
            for text in data:
                self.storage.append(text)
        else:
            raise Exception("Improper string data")


if __name__ == "__main__":
    text_processor = TextProcessor()
    numeric_processor = NumericProcessor()
    log_processor = LogProcessor()
    data: Any = None
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    print("Trying to validate input '42':", numeric_processor.validate(42))
    print("Trying to validate input 'Hello':",
          numeric_processor.validate("Hello"))
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric_processor.ingest("foo")
    except Exception as e:
        print("got exception:", e)
    data = [1, 2, 3, 4, 5]
    print("Processing data:", data)
    numeric_processor.ingest(data)
    print("Extracting 3 values...")
    for i in range(3):
        rank, value = numeric_processor.output()
        print(f"numeric value {rank}: {value}")
    print()
    print("Testing Text Processor...")
    print("Trying to validate input '42':", text_processor.validate(42))
    data = ["Hello", "Nexus", "World"]
    print("Processing data:", data)
    text_processor.ingest(data)
    print("Extracting 1 value...")
    for i in range(1):
        rank, value = text_processor.output()
        print(f"Text value {rank}: {value}")
    print()
    print("Testing Log Processor...")
    print("Trying to validate input 'Hello':", log_processor.validate("Hello"))
    data = [{"log_level": "NOTICE", "log_message": "Connection to server"},
            {"log_level": "ERROR", "log_message": "Unauthorized access!!"}]
    print("Processing data:", data)
    log_processor.ingest(data)
    print("Extracting 2 values...")
    for i in range(2):
        rank, value = log_processor.output()
        print(f"Log entry {rank}: {value}")
