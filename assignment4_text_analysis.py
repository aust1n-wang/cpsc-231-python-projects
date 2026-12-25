# Course: CPSC 231, Fall 2026
# Assignment: Assignment 4 (Pair project)
# Description: A text analysis program that counts paragraphs, sentences, words, and the most frequent words in an input file.

INPUT_EXT = ".in"
OUT_EXT = ".out"
PUNCTUATIONS_TO_STRIP = ".,!?; "
SENTENCE_ENDINGS = (".", "!", "?")


def getfileNames():
    # Prompt for input file name and build matching .in and .out file names.
    userinput = input("Enter the name of the file: ")
    if userinput.endswith(INPUT_EXT):
        basename = userinput[: len(userinput) - len(INPUT_EXT)]
    else:
        basename = userinput

    in_filename = basename + INPUT_EXT
    out_filename = basename + OUT_EXT
    return in_filename, out_filename


def openandloadfile(in_filename):
    # Open input file, read all lines into a list, and close the file.
    infile = open(in_filename, "r")
    lines = infile.readlines()
    infile.close()
    return lines


def readParagraphs(lines):
    # Group non-empty lines separated by blank lines into paragraph strings.
    paragraphs = []
    current_para = ""

    for line in lines:
        stripped_line = line.rstrip("\n")
        if stripped_line == "":
            if current_para != "":
                paragraphs.append(current_para.strip())
                current_para = ""
        else:
            current_para = current_para + " " + stripped_line

    if current_para != "":
        paragraphs.append(current_para.strip())

    return paragraphs


def analyze_paragraphs(paragraphs):
    # Count sentences per paragraph, words per paragraph, total words, and word frequencies.
    para_stats = []
    total_words = 0
    word_counts = {}

    for paragraph in paragraphs:
        sentence_count = 0
        for ch in paragraph:
            if ch in SENTENCE_ENDINGS:
                sentence_count += 1

        word_count = 0
        tokens = paragraph.split()
        for token in tokens:
            clean_word = token.strip(PUNCTUATIONS_TO_STRIP).lower()
            if clean_word != "":
                word_count += 1
                total_words += 1
                if clean_word in word_counts:
                    word_counts[clean_word] += 1
                else:
                    word_counts[clean_word] = 1

        para_stats.append((sentence_count, word_count))

    return para_stats, total_words, word_counts


def findMostFrequentWords(word_counts):
    # Find all words tied for the highest count and return them with max_count.
    max_count = 0
    most_frequent_words = []

    for word in word_counts:
        if word_counts[word] > max_count:
            max_count = word_counts[word]

    if max_count > 0:
        for word in word_counts:
            if word_counts[word] == max_count:
                most_frequent_words.append(word)

    return most_frequent_words, max_count


def writeReport(out_filename, para_stats, total_words, most_frequent_words, max_count):
    # Write formatted paragraph counts, total words, and most frequent words to .out.
    outfile = open(out_filename, "w")

    outfile.write("# of paragraphs: " + str(len(para_stats)) + "\n")

    para_num = 1
    for sentence_count, word_count in para_stats:
        outfile.write("\n")
        outfile.write("Paragraph " + str(para_num) + ":\n")
        outfile.write("# of sentences: " + str(sentence_count) + "\n")
        outfile.write("# of words: " + str(word_count) + "\n")
        para_num += 1

    outfile.write("\n")
    outfile.write("Total # of words: " + str(total_words) + "\n")

    if max_count == 1:
        unit = "time"
    else:
        unit = "times"

    if len(most_frequent_words) == 1:
        outfile.write(
            "Most frequent word: "
            + most_frequent_words[0]
            + " ("
            + str(max_count)
            + " "
            + unit
            + ")\n"
        )
    else:
        outfile.write("Most frequent words:\n")
        for word in most_frequent_words:
            outfile.write(word + " (" + str(max_count) + " " + unit + ")\n")

    outfile.close()
    return None


def main():
    # Coordinate file loading, text analysis, and report output without global state.
    in_filename, out_filename = getfileNames()
    lines = openandloadfile(in_filename)
    paragraphs = readParagraphs(lines)
    para_stats, total_words, word_counts = analyze_paragraphs(paragraphs)
    most_frequent_words, max_count = findMostFrequentWords(word_counts)
    writeReport(out_filename, para_stats, total_words, most_frequent_words, max_count)
    return None


main()
