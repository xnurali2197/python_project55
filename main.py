class CSVReader:
    def __init__(self, filename):
        self.filename = filename
        self.file = open(filename, 'r')
        self.reader = None

    def read(self):
        import csv
        self.reader = csv.reader(self.file)
        return list(self.reader)

    def close(self):
        self.file.close()

    def read_line(self):
        line = self.file.readline()
        return line.strip()

    def read_all_lines(self):
        lines = self.file.readlines()
        return [line.strip() for line in lines]

    def read_specific_column(self, column_index):
        import csv
        self.file.seek(0)
        self.reader = csv.reader(self.file)
        column_values = []
        for row in self.reader:
            column_values.append(row[column_index])
        return column_values

    def get_column_names(self):
        import csv
        self.file.seek(0)
        self.reader = csv.reader(self.file)
        column_names = next(self.reader)
        return column_names

    def get_number_of_rows(self):
        import csv
        self.file.seek(0)
        self.reader = csv.reader(self.file)
        rows = list(self.reader)
        return len(rows)

    def get_number_of_columns(self):
        import csv
        self.file.seek(0)
        self.reader = csv.reader(self.file)
        rows = list(self.reader)
        if rows:
            return len(rows[0])
        else:
            return 0

class CSVWriter:
    def __init__(self, filename):
        self.filename = filename
        self.file = open(filename, 'w')
        self.writer = None

    def write(self, data):
        import csv
        self.writer = csv.writer(self.file)
        self.writer.writerows(data)

    def close(self):
        self.file.close()

    def write_row(self, row):
        import csv
        self.writer = csv.writer(self.file)
        self.writer.writerow(row)

    def write_column(self, column):
        import csv
        self.writer = csv.writer(self.file)
        for value in column:
            self.writer.writerow([value])

def main():
    reader = CSVReader('example.csv')
    print(reader.read())
    print(reader.get_column_names())
    print(reader.get_number_of_rows())
    print(reader.get_number_of_columns())
    reader.close()

    writer = CSVWriter('example2.csv')
    writer.write([['Name', 'Age'], ['John', 25], ['Alice', 30]])
    writer.close()

if __name__ == "__main__":
    main()