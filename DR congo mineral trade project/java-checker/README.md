# Mineral export CSV checker

This small Java program checks the project's mineral export CSV before you import it.
It looks for:

- Missing `mineral` or `source` text
- Years that are not whole numbers from 1900 to 2100
- Export values that are not numbers or are negative
- Duplicate `mineral` + `year` pairs
- Rows with the wrong number of CSV columns

It does not verify whether a source or trade value is factually correct, and it cannot detect an entirely missing mineral/year row. It only checks rows that are present in the CSV.

## Run it on Windows

Install a Java JDK first (the JDK includes `javac`, the Java compiler). Then open PowerShell in this `java-checker` folder and run:

```powershell
javac CsvChecker.java
java CsvChecker ..\mineral_exports.csv
```

You can also pass another CSV path:

```powershell
java CsvChecker "C:\path\to\another-file.csv"
```

The checker prints a summary. It exits with code `0` when all rows pass, `1` when it finds data issues, and `2` if the CSV file cannot be found.
