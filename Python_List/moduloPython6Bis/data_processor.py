from abc import ABC, abstractmethod
from typing import Any, Sequence


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._data: list[str] = []
        self._rank = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise IndexError("No data available")

        item = self._data.pop(0)
        rank = self._rank
        self._rank += 1

        return rank, item


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if type(data) in (int, float):
            return True

        if isinstance(data, (list, tuple)):
            return all(type(item) in (int, float) for item in data)

        return False

    def ingest(
        self,
        data: int | float | Sequence[int | float]
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, (list, tuple)):
            for item in data:
                self._data.append(str(item))
        else:
            self._data.append(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True

        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)

        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        if isinstance(data, list):
            for item in data:
                self._data.append(item)
        else:
            self._data.append(data)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return (
                all(isinstance(key, str) for key in data)
                and all(isinstance(value, str) for value in data.values())
            )

        if isinstance(data, list):
            return all(
                isinstance(item, dict)
                and all(isinstance(key, str) for key in item)
                and all(isinstance(value, str) for value in item.values())
                for item in data
            )

        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        logs = data if isinstance(data, list) else [data]

        for log in logs:
            level = log.get("log_level", "")
            message = log.get("log_message", "")
            self._data.append(f"{level}: {message}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")

    # Numeric Processor
    print("Testing Numeric Processor...")
    numeric = NumericProcessor()

    print(
        f"Trying to validate input '42': "
        f"{numeric.validate(42)}"
    )
    print(
        f"Trying to validate input 'Hello': "
        f"{numeric.validate('Hello')}"
    )

    print(
        "Test invalid ingestion of string 'foo' "
        "without prior validation:"
    )
    invalid_data: Any = "foo"
    try:
        numeric.ingest(invalid_data)
    except ValueError as error:
        print(f"Got exception: {error}")

    numbers = [1, 2, 3, 4, 5]
    print(f"Processing data: {numbers}")
    numeric.ingest(numbers)

    print("Extracting 3 values...")
    for i in range(3):
        rank, value = numeric.output()
        print(f"Numeric value {rank}: {value}")

    # Text Processor
    print("Testing Text Processor...")
    text = TextProcessor()

    print(
        f"Trying to validate input '42': "
        f"{text.validate(42)}"
    )

    words = ["Hello", "Nexus", "World"]
    print(f"Processing data: {words}")
    text.ingest(words)

    print("Extracting 1 value...")
    for i in range(1):
        rank, value = text.output()
        print(f"Text value {rank}: {value}")

    # Log Processor
    print("Testing Log Processor...")
    logs = LogProcessor()

    print(
        f"Trying to validate input 'Hello': "
        f"{logs.validate('Hello')}"
    )

    log_data = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server"
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!"
        }
    ]

    print(f"Processing data: {log_data}")
    logs.ingest(log_data)

    print("Extracting 2 values...")
    for i in range(2):
        rank, value = logs.output()
        print(f"Log entry {rank}: {value}")
