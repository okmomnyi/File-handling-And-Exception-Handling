# process_text.py

# This program reads a text file, counts the words,
# converts all text to uppercase, and saves the results to another file.

# open the input file and read it
try:
    file = open("input.txt", "r")
    text = file.read()
    file.close()
except:
    print("Could not open input.txt!")
    exit()

# count the words
words = text.split()
word_count = len(words)

# convert text to uppercase
upper_text = text.upper()

# write the processed text and word count to output.txt
out = open("output.txt", "w")
out.write("PROCESSED TEXT:\n")
out.write(upper_text + "\n\n")
out.write("WORD COUNT: " + str(word_count) + "\n")
out.close()

# print success message
print("File 'output.txt' was created successfully!")
