import csv
import sys
from tabulate import tabulate


class FastaParser:
    def __init__(self,text):
        self.text = text
        self.seq = {}
    def parse(self):
        header = ""
        for line in self.text.splitlines():
            line = line.strip()
            if not line:
                continue
            if line.startswith(">"):
                header = line[1:]
                self.seq[header] = ""
            else:
                self.seq[header] += line
                        
    def analyze(self):
        results = []
        for seq_id, sequence in self.seq.items():
            length = len(sequence)
            codons = length // 3
            gc = round(((sequence.count("G") + sequence.count("C")) / length) * 100,2)
            results.append([seq_id,length,codons,gc])
        with open("Summary.csv","w",newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Sequence ID","Length","Codons","GC content(%)"])
            writer.writerows(results)
                
            
            
def main():
    if len(sys.argv) < 2:
        file_name = input("Name of the FASTA file: ")
        
    elif len(sys.argv) == 2:
        file_name = sys.argv[1]
        
    with open(file_name,"r") as file:
        text = file.read()
    parser = FastaParser(text)
    parser.parse()
    parser.analyze()
    with open("Summary.csv","r") as f:
        reader = csv.DictReader(f)
        table = tabulate(reader,headers="keys",tablefmt="grid")
        print(table)

        
    
    
    
if __name__ == "__main__":
    main()  