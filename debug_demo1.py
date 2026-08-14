import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


def calculate_average(numbers):
    """Calculates the average but fails on an empty list."""
    logger.info(f"Received data: {numbers}")
    # Check for empty list
    total = sum(numbers)
    count = len(numbers)
    return total / count


def process_data(data_list):
    results = []
    for i, data in enumerate(data_list):
        try:
            avg = calculate_average(data)
            results.append(avg)
            logger.info(f"Processed data at index {i}: Average = {avg}")
        except ZeroDivisionError as e:
            logger.error(
                f"Error processing data at index {i}: {e} (data: {data})"
            )
    return results


if __name__ == "__main__":
    test_sets = [
        [10, 20, 30, 40, 50],
        [],
        [5, 15, 25]
    ]
    print(process_data(test_sets))
