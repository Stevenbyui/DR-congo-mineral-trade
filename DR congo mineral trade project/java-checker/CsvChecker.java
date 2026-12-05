import java.io.BufferedReader;
import java.io.IOException;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

/**
 * Checks the project's mineral export CSV for missing fields, invalid values,
 * and duplicate mineral/year records.
 */
public class CsvChecker {
    private static final String[] REQUIRED_COLUMNS = {
        "mineral", "year", "export_value_usd_billions", "source"
    };

    public static void main(String[] args) throws IOException {
        Path csvPath = args.length > 0
            ? Paths.get(args[0])
            : Paths.get("..", "mineral_exports.csv");

        if (!Files.isRegularFile(csvPath)) {
            System.err.println("CSV file not found: " + csvPath.toAbsolutePath());
            System.err.println("Usage: java CsvChecker [path-to-csv]");
            System.exit(2);
        }

        int errors = 0;
        int rowsChecked = 0;
        int rowsPassed = 0;
        Set<String> mineralYears = new HashSet<String>();

        try (BufferedReader reader = Files.newBufferedReader(csvPath, StandardCharsets.UTF_8)) {
            String headerLine = reader.readLine();
            if (headerLine == null) {
                System.err.println("CSV is empty.");
                System.exit(1);
                return;
            }

            List<String> headers;
            try {
                headers = parseCsvLine(headerLine);
            } catch (IllegalArgumentException exception) {
                System.err.println("Invalid CSV header: " + exception.getMessage());
                System.exit(1);
                return;
            }

            Map<String, Integer> columns = new HashMap<String, Integer>();
            for (int i = 0; i < headers.size(); i++) {
                columns.put(headers.get(i).trim().toLowerCase(Locale.ROOT), i);
            }

            boolean hasAllColumns = true;
            for (String required : REQUIRED_COLUMNS) {
                if (!columns.containsKey(required)) {
                    System.err.println("Missing required column: " + required);
                    errors++;
                    hasAllColumns = false;
                }
            }
            if (!hasAllColumns) {
                System.err.println("Add the required columns, then run the checker again.");
                System.exit(1);
                return;
            }

            String line;
            int lineNumber = 1;
            while ((line = reader.readLine()) != null) {
                lineNumber++;
                if (line.trim().isEmpty()) {
                    continue;
                }
                rowsChecked++;

                List<String> fields;
                try {
                    fields = parseCsvLine(line);
                } catch (IllegalArgumentException exception) {
                    System.err.println("Line " + lineNumber + ": " + exception.getMessage());
                    errors++;
                    continue;
                }

                if (fields.size() != headers.size()) {
                    System.err.println("Line " + lineNumber + ": expected " + headers.size()
                        + " columns but found " + fields.size() + ".");
                    errors++;
                    continue;
                }

                String mineral = valueAt(fields, columns.get("mineral")).trim();
                String yearText = valueAt(fields, columns.get("year")).trim();
                String exportValueText = valueAt(fields, columns.get("export_value_usd_billions")).trim();
                String source = valueAt(fields, columns.get("source")).trim();
                int rowErrors = 0;

                if (mineral.isEmpty()) {
                    report(lineNumber, "mineral is blank.");
                    rowErrors++;
                }
                if (source.isEmpty()) {
                    report(lineNumber, "source is blank.");
                    rowErrors++;
                }

                Integer year = null;
                try {
                    year = Integer.valueOf(yearText);
                    if (year.intValue() < 1900 || year.intValue() > 2100) {
                        report(lineNumber, "year must be between 1900 and 2100.");
                        rowErrors++;
                    }
                } catch (NumberFormatException exception) {
                    report(lineNumber, "year must be a whole number.");
                    rowErrors++;
                }

                BigDecimal exportValue = null;
                try {
                    exportValue = new BigDecimal(exportValueText);
                    if (exportValue.signum() < 0) {
                        report(lineNumber, "export_value_usd_billions cannot be negative.");
                        rowErrors++;
                    }
                } catch (NumberFormatException exception) {
                    report(lineNumber, "export_value_usd_billions must be a number.");
                    rowErrors++;
                }

                if (!mineral.isEmpty() && year != null) {
                    String key = mineral.toLowerCase(Locale.ROOT) + "|" + year;
                    if (!mineralYears.add(key)) {
                        report(lineNumber, "duplicate mineral/year pair: " + mineral + " / " + year + ".");
                        rowErrors++;
                    }
                }

                if (rowErrors == 0) {
                    rowsPassed++;
                } else {
                    errors += rowErrors;
                }
            }
        }

        System.out.println("CSV checked: " + csvPath.toAbsolutePath());
        System.out.println("Rows checked: " + rowsChecked);
        System.out.println("Rows passed:  " + rowsPassed);
        System.out.println("Issues found: " + errors);
        if (errors == 0) {
            System.out.println("All checked rows look good.");
        } else {
            System.exit(1);
        }
    }

    private static String valueAt(List<String> fields, int index) {
        return fields.get(index);
    }

    private static void report(int lineNumber, String message) {
        System.err.println("Line " + lineNumber + ": " + message);
    }

    /** Parses one CSV line, including commas and escaped quotes inside quoted fields. */
    private static List<String> parseCsvLine(String line) {
        List<String> fields = new ArrayList<String>();
        StringBuilder field = new StringBuilder();
        boolean insideQuotes = false;

        for (int i = 0; i < line.length(); i++) {
            char current = line.charAt(i);
            if (current == '"') {
                if (insideQuotes && i + 1 < line.length() && line.charAt(i + 1) == '"') {
                    field.append('"');
                    i++;
                } else {
                    insideQuotes = !insideQuotes;
                }
            } else if (current == ',' && !insideQuotes) {
                fields.add(field.toString());
                field.setLength(0);
            } else {
                field.append(current);
            }
        }

        if (insideQuotes) {
            throw new IllegalArgumentException("quoted field was not closed on this line.");
        }
        fields.add(field.toString());
        return fields;
    }
}
