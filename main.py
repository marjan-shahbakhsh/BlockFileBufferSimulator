import csv
import math


#------------------------------
# 1. Read CSV File
#------------------------------

def read_csv(filename):
    with open(filename, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        records = list(reader)
    return records

#------------------------------
# 2. Calculate Block Info
#------------------------------

def calculate_blocks(total_records, block_size, record_size, header_size):
    usable_space = block_size - header_size
    if usable_space <= 0 or record_size <= 0:
        raise ValueError("Invalid block or record size")
    bfr = usable_space // record_size
    if bfr == 0:
        raise ValueError("No record fits in a block")
    total_blocks = math.ceil(total_records / bfr)
    data_space = total_records * record_size
    header_space = total_blocks * header_size
    allocated_space = total_blocks * block_size
    unused_space = (allocated_space - data_space - header_space)

    print("\n--- BLOCK INFORMATION ---")
    print("Total Records:", total_records)
    print("BFR:", bfr)
    print("Total Blocks:", total_blocks)
    print("Data Space:", data_space)
    print("Header Space:", header_space)
    print("Allocated Space:", allocated_space)
    print("Unused Space:", unused_space)

    return bfr, total_blocks

#------------------------------
# 3. Find Record Location
#------------------------------

def find_record(record_number, bfr, record_size, header_size):
    if record_number < 1:
        raise ValueError("Record number must be positive")

    index = record_number - 1

    block_number = index // bfr
    position = index % bfr

    offset = header_size + position * record_size

    print("\n--- RECORD LOCATION ---")
    print("Record:", record_number)
    print("Block:", block_number)
    print("Position:", position)
    print("Offset inside block:", offset)

#------------------------------
# 4. Buffer Simulation
#------------------------------

def simulate_buffer(access_sequence, capacity, algorithm):
    if capacity < 1:
        raise ValueError("Buffer capacity must be positive")

    buffer = []
    disk_reads = 0

    print("\n---", algorithm, "SIMULATION ---")

    for block in access_sequence:
        if block in buffer:
            print("Block", block, ":HIT")

            if algorithm == "LRU":
                buffer.remove(block)
                buffer.append(block)
        else:
            print("Block", block, ":MISS")
            disk_reads += 1

            if len(buffer) == capacity:
                removed = buffer.pop(0)
                print("Removed block:", removed)
            buffer.append(block)

        print("Buffer:", buffer)

    print("Total Disk Reads:", disk_reads)

    return disk_reads

#------------------------------
# 5. Main Program
#------------------------------

def main():
    filename = "Students.csv"

    block_size = 1024
    record_size = 100
    header_size = 24
    buffer_capacity = 3

    #Read CSV
    records = read_csv(filename)

    total_records = len(records)

    print("\nTotal records in CSV:", total_records)

    #Calculate block information
    bfr, total_blocks = calculate_blocks(total_records, block_size, record_size, header_size)

    #Get record number from user
    while True:
        try:
            record_number = int(input("\nEnter record number: "))

            if 1 <= record_number <= total_records:
                break
            else:
                print("Invalid record number! Please enter a number between 1 and", total_records)

        except ValueError:
            print("Invalid input! Please enter a numeric value.")
    find_record(record_number, bfr, record_size, header_size)
    student = records[record_number - 1]

    print("\n--- STUDENT INFORMATION ---")
    print("Name:", student["Name"])
    print("Grade:", student["Grade"])

    #Sequential reading
    sequential_sequence = list(range(total_blocks))

    print("\n--- SEQUENTIAL READING ---")

    fifo_reads = simulate_buffer(sequential_sequence, buffer_capacity, "FIFO")

    lru_reads = simulate_buffer(sequential_sequence, buffer_capacity, "LRU")

    print("\n--- COMPARISON ---")
    print("FIFO:", fifo_reads)
    print("LRU:", lru_reads)

    # Additional test to compare replacement policies
    test_sequence = [0, 1, 2, 0, 3, 1, 4, 0]

    print("\n--- REPEATED ACCESS TEST ---")

    fifo_test = simulate_buffer(test_sequence, buffer_capacity, "FIFO")
    lru_test = simulate_buffer(test_sequence, buffer_capacity, "LRU")

    print("\n--- FINAL COMPARISON ---")
    print("FIFO reads:", fifo_test)
    print("LRU reads:", lru_test)


if __name__ == "__main__":
    main()