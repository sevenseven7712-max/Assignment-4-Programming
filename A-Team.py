# PROG 1015 - Assignment 4
# Program 1 – The A-Team
# Reads, transforms, and saves text from a file
# Sherman Shamo

# Pseudocode
'''BEGIN

FUNCTION read_file(filename):
    OPEN the file in read mode
    READ all lines into a list
    STRIP newline characters from each line
    RETURN the list of lines

FUNCTION process_lines(lines):
    SELECT a random index to omit
    INITIALIZE an empty list for altered lines
    FOR each line with its index:
        IF index == random index:
            SKIP this line
        IF length of line > 20:
            CONVERT line to lowercase
        ELSE:
            CONVERT line to uppercase
        ADD line number at the beginning
        APPEND altered line to altered list
    RETURN altered list

FUNCTION write_file(filename, lines):
    OPEN the file in write mode
    WRITE each line followed by newline

MAIN PROGRAM:
    CALL read_file("ateam_original.txt") → original_lines
    DISPLAY original_lines
    CALL process_lines(original_lines) → altered_lines
    DISPLAY altered_lines
    CALL write_file("ateam_altered.txt", altered_lines)

END''' 

import random

