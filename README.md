# BlockFileBufferSimulator

A Python-based educational project that simulates block file organization and buffer management.


## Project Overview

This project demonstrates how records are organized into blocks and how a buffer manager handles block access using FIFO and LRU replacement algorithms.

## Features

- Calculates the Blocking Factor (BFR).
- Maps logical records to block numbers and positions.
- Calculates storage space and unused space.
- Simulates sequential block reading.
- Simulates buffer management using FIFO and LRU algorithms.
- Compares the number of disk reads for different access sequences.

## Project Structure

- `main.py` - Main Python program.
- `Students.csv` - Sample CSV dataset containing 20 fictional student records.
- `.gitignore` - Specifies files and folders excluded from Git.

## Technologies

- Python
- CSV
- Git and GitHub

## How to run

1. Install Python 3.
2. Clone or download this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

## Note

This is an educational simulation. It calculates block organization and simulates buffer operations; it does not physically store records in binary disk blocks.