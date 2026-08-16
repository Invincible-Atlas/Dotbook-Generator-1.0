import sys
import re
import pdfplumber

pdfPaths = sys.argv[1:]
# pdfPath: str = sys.argv[1]
setDict: dict[str, list[str]] = {}
labelRegex = r"(?<=Label: ).*?(?= ID)"
setRegex = r"\d{1,2}[A-Z]? {1,2}\d{1,2}.*?(?= *\d{1,2}[A-Z]? {1,2}\d{1,2}|$)"
setNumRegex = r"(\d{1,2})([A-Z]?) {1,2}\d{1,2}.*?(?= *\d{1,2}[A-Z]? {1,2}\d{1,2}|$)"
spaceRegex = r" {2,}"

for p in range(len(pdfPaths)):
    pdfPath = pdfPaths[p]
    # Open the pdf
    with pdfplumber.open(pdfPath) as pdf:
        # Get the list of pages
        pages = pdf.pages
        # Process one page at a time to reduce memory usage
        for i in range(len(pages)):
            page = pages[i]
            # Get the text in the page
            text = page.extract_text(layout=True)
            # print(text)
            # Split the text into lines
            lines = text.split("\n")
            # Initialize array of performer labels. Once found, these will be things like "B8" or "TB6"
            labels = ["none", "none"]
            for j in range(len(lines)):
                line = lines[j].strip()
                # If the line is a header, look for the performer labels
                if("Performer" in line):
                    labels = re.findall(labelRegex, line)
                # Filter out header lines
                elif("Set" in line):
                    pass
                # Filter out footer lines 
                elif("Printed" in line):
                    pass
                # All other lines are either blank or contain the actual set data
                else:
                    # I want to call these sets, but "set" is a reserved keyword
                    instructions = re.findall(setRegex, line)
                    if(len(instructions) > 0 and len(instructions) != len(labels)):
                        print("Instructions and labels don't match! Something's gone wrong!")
                    for j in range(len(instructions)):
                        # Get the instruction
                        instruction = instructions[j]
                        # Get the instruction's corresponding label
                        label = labels[j]
                        # Append the instruction to the corresponding entry in the setDict
                        if(label in setDict):
                            setDict[label].append(instruction)
                        else:
                            setDict[label] = [instruction]
            page.close() 

labels = list(setDict.keys())
outStr = ""
for i in range(len(labels)):
    label = labels[i]
    outStr += label + ","
    instructions = setDict[label]
    for j in range(len(instructions)):
        instruction = instructions[j]
        if(instruction.startswith("22") and instructions[j-1].startswith("22")):
            instruction = instruction.replace("22", "22A")
        instruction = instruction.replace("Left", "Side 1")
        instruction = instruction.replace("Right", "Side 2")
        # setNum = re.findall(setNumRegex, instruction)[0]
        # if(setNum[1]):
            # instruction = instruction.replace(setNum[0] + setNum[1], setNum[0] + " " + setNum[1])

        outStr += instruction + ("," if j < len(instructions) - 1 else "")

    if(i < len(labels) -1):
        outStr += "\n"

outStr = re.sub(spaceRegex, " ", outStr)

with open("./coordinates.csv", "w") as file:
    file.write(outStr)