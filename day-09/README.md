# Day 9: SSH Authentication Log Analysis

## Objective
Developed a Python script to analyze SSH authentication logs and identify IP addresses showing suspicious login activity.

## What I Built
Created `bruteforce.py` using Python's `re` module and `Counter` from the collections module to extract, count, and analyze failed and successful login attempts by IP address.

## What It Printed
- Total log entries: 10
- Failed login attempts: 8
- Successful login attempts: 2
- Suspicious IP detected: `192.168.1.10`
- Detection result: Possible brute-force activity.

## What I Learned
- Analyzing SSH authentication logs using regular expressions.
- Counting login attempts using Python's Counter.
- Identifying suspicious login patterns using configurable thresholds.
- Understanding false positives and the limitations of threshold-based detection.

## Additional Experiment
Changed the detection threshold from 5 to 3 and observed how detection sensitivity changes.

## Dataset
Used simulated SSH authentication log entries for testing and analysis.

## Output

![output](output_day9.png)