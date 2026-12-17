"""Layered, Not Bitter: one-line entry for make.fun.

The program writes exactly one line - a short iced matcha latte recipe in grams with whisking, layering and a temperature tip - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 326 UTF-8 characters, inside the 1-500 gate.
"""
import os

LINE = 'Whisk 5g sifted ceremonial matcha into 50g water at 80C in a W motion until glossy foam forms. Stir in 10g sugar syrup. Fill a glass with 130g ice and 170g cold milk, then pour the matcha over the back of a spoon so it floats in a green layer. Tip: water hotter than 80C makes matcha bitter, so let the kettle rest one minute.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
