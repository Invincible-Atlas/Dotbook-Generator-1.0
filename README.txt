Usage:
    1. Make sure you have an up-to-date version of Java installed on your computer
    2. Double-click on Dotbook-1.0.jar or open a terminal in this directory and run `java -jar ./Dotbook-1.0.jar`
    3. Enter your Performer ID (e.g., B8 or TBN3), the set you would like the dotbook to start at, and the set you would like the dotbook to end at into the corresponding boxes. The final set in our show is set 62 FYI
    4. Press "Submit". A message should appear saying that your dotbook has succesfully been created
    5. The dotbook will be in a folder named "dotbook_output" in this directory


Original code: https://github.com/irwin-deng/Dotbook-Generator
Modified by Isaac Black
Modifications I made:
    * Added user input validation
    * Made number of sets and number of performers calculated at runtime, rather than hardcoded
    * Altered dotbook layout
    * Made dotsheet parsing case-insensitive
    * Fixed resource leaks
    * Prevented the program from crashing if it couldn't find measure markings in the dotsheet
    * Made the program treat "Front" and "Home" as well as and "Back" and "Visitor" as identical
    * Changed dotbook font from Comic Sans to Arial
    * Provided dotsheet data for our show