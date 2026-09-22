#!/usr/bin/env python3

from typing import Any, Protocol
from abc import abstractmethod, ABC


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.storage: list[str] = []
        self.rank = 0
        self.total_processed = 0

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
            self.total_processed += 1
        elif (isinstance(data, list) and
                all(isinstance(num, (int, float)) for num in data)):
            for num in data:
                self.storage.append(str(num))
                self.total_processed += 1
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
            self.total_processed += 1
        elif (isinstance(data, list) and
              all(isinstance(dic, dict) and len(dic) == 2 and
                  all(isinstance(k, str) and isinstance(v, str)
                      for k, v in dic.items()) for dic in data)):
            for dic in data:
                values = [value for value in dic.values()]
                self.storage.append(values[0] + ": " + values[1])
                self.total_processed += 1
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
            self.total_processed += 1
        elif isinstance(data, list) and all(isinstance(x, str)
                                            for x in data):
            for text in data:
                self.storage.append(text)
                self.total_processed += 1
        else:
            raise Exception("Improper string data")


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass


class CSVExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        output = [t[1] for t in data]
        print("CSV Output:")
        print(",".join(output))


class JSONExportPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        output = {f"item_{rank}": value for rank, value in data}
        print("JSON Output:")
        print(str(output).replace("'", '"'))


class DataStream():
    def __init__(self) -> None:
        self.data_processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        if not isinstance(proc, DataProcessor):
            print("The provided DataProcessor is not valid.")
            return
        self.data_processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        if not self.data_processors:
            print("No processor found, no data")
        for s in stream:
            for proc in self.data_processors:
                if proc.validate(s):
                    proc.ingest(s)
                    break
            else:
                print("DataStream error - Can't process element in stream:", s)

    def print_processors_stats(self) -> None:
        if not self.data_processors:
            print("No processor found, no data")
            return
        for proc in self.data_processors:
            print(proc.__class__.__name__.replace("Processor", " Processor:"),
                  f"total {proc.total_processed} items processed,",
                  f"remaining {len(proc.storage)} on processor")

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        if nb <= 0:
            print("Invalid number (nb > 0)")
            return
        for proc in self.data_processors:
            output: list[tuple[int, str]] = []
            for _ in range(min(nb, len(proc.storage))):
                output.append(proc.output())
            plugin.process_output(output)


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===")
    print()
    print("Initialize Data Stream...")
    num_proc = NumericProcessor()
    text_proc = TextProcessor()
    log_proc = LogProcessor()
    csv = CSVExportPlugin()
    json = JSONExportPlugin()
    ds = DataStream()
    print("== DataStream statistics ==")
    ds.print_processors_stats()
    print()
    print("Registering Processors")
    ds.register_processor(num_proc)
    ds.register_processor(text_proc)
    ds.register_processor(log_proc)
    print()
    stream = ["Hello world", [3.14, -1, 2.71],
              [
                {
                    "log_level": "WARNING",
                    "log_message": "Telnet access! Use ssh instead"
                },
                {
                    "log_level": "INFO",
                    "log_message": "User wil is connected"
                }
              ], 42, ["Hi", "five"]]
    print("Send first batch of data on stream:", stream)
    ds.process_stream(stream)
    print()
    print("== DataStream statistics ==")
    ds.print_processors_stats()
    print()
    print("Send 3 processed data from each processor to a CSV plugin:")
    ds.output_pipeline(3, csv)
    print()
    print("== DataStream statistics ==")
    ds.print_processors_stats()
    print()
    stream = [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'],
              [
                {'log_level': 'ERROR', 'log_message': '500 server crash'},
                {'log_level': 'NOTICE',
                    'log_message': 'Certificate expires in 10 days'}
              ], [32, 42, 64, 84, 128, 168], 'World hello']
    print("Send another batch of data:", stream)
    ds.process_stream(stream)
    print()
    print("== DataStream statistics ==")
    ds.print_processors_stats()
    print()
    print("Send 5 processed data from each processor to a JSON plugin:")
    ds.output_pipeline(5, json)
    print()
    print("== DataStream statistics ==")
    ds.print_processors_stats()
