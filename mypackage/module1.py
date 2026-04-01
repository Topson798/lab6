def write_numbers(filename, numbers):
    with open(filename, "w") as f:
        for num in numbers:
            f.write(str(num) + " ")


def filter_numbers(input_file, output_file, k):
    with open(input_file, "r") as f:
        nums = list(map(int, f.read().split()))

    result = [x for x in nums if x % k != 0]

    with open(output_file, "w") as f:
        for num in result:
            f.write(str(num) + " ")

    return result


def read_file(filename):
    with open(filename, "r") as f:
        return f.read()