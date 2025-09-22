from pypdf import PdfReader, PdfWriter

def split_ranges(infile: str, ranges: list, out_prefix: str):
    # ranges: lijst van (start, end) in 0-based inclusief start, inclusief end
    reader = PdfReader(infile)
    for idx, (start, end) in enumerate(ranges, start=1):
        writer = PdfWriter()
        for p in range(start, end + 1):
            writer.add_page(reader.pages[p])
        with open(f"output/{out_prefix}_{idx:02}.pdf", "wb") as f:
            writer.write(f)

if __name__ == "__main__":
    input_folder = 'input/'
    filename = 'Stille helden_trombone_1.pdf'
    split_ranges(f"{input_folder}{filename}", [(0,0), (3,3), (1,1), (2,2), (3,3), (9,9), (2,2), (6,7), (8,8), (21,23), (20,20), (18,19), (2,2), (4,4), (10,12), (21,23), (17,17), (13,13)], "Stille Helden Trombone 1")
