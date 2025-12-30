#include <iostream>
#include <string>
#include <cctype>
#include <algorithm>

using namespace std;

// Constants
const int MAX_ROWS = 100;
const int MAX_COLUMNS = 10;

// Function Prototypes
bool isValidInt(const string& input);
bool containsDigit(const string& input);
string toLowerCase(string str);
void displayCSV(string table[][MAX_COLUMNS], int rows, int cols, string columnNames[]);

int main() {
    string sheetName;
    string table[MAX_ROWS][MAX_COLUMNS];
    string columnNames[MAX_COLUMNS];
    string columnTypes[MAX_COLUMNS];

    int rows = 0;
    int cols;
    char choice;

    cout << "   STUDENT ATTENDANCE TRACKER - MILESTONE 1\n";
    cout << "-------------------------------------------\n";

    // Sheet name setup
    cout << "Enter attendance sheet name: ";
    getline(cin, sheetName);
    cout << "Attendance sheet \"" << sheetName << "\" created successfully.\n\n";

    // Column setup with validation
    cout << "Enter number of columns (1 - 10): ";
    while (!(cin >> cols) || cols < 1 || cols > MAX_COLUMNS) {
        cout << "Invalid input. Enter a number between 1 and 10: ";
        cin.clear();
        cin.ignore(1000, '\n');
    }
    cin.ignore(); // Clear buffer

    for (int i = 0; i < cols; i++) {
        cout << "\nEnter name for column " << (i + 1) << ": ";
        getline(cin, columnNames[i]);

        cout << "Enter type for column " << (i + 1) << " (INT / TEXT): ";
        string type;
        getline(cin, type);

        for (char &c : type) c = toupper(c);

        if (type != "INT" && type != "TEXT") {
            cout << "Invalid type. Defaulting to TEXT.\n";
            columnTypes[i] = "TEXT";
        } else {
            columnTypes[i] = type;
        }
    }

    // Main Row Insertion Loop
    bool keepAdding = true;
    while (rows < MAX_ROWS && keepAdding) {
        cout << "\n--- Insert New Attendance Row (" << rows + 1 << "/" << MAX_ROWS << ") ---\n";
        bool rowValid = true;
        string tempRow[MAX_COLUMNS];

        for (int c = 0; c < cols; c++) {
            string input;
            string colNameLower = toLowerCase(columnNames[c]);

            if (colNameLower == "status") {
                cout << "Enter " << columnNames[c] << " (1 for present, 0 for absent): ";
            } else {
                cout << "Enter " << columnNames[c] << " (" << columnTypes[c] << "): ";
            }

            getline(cin, input);

            // INT validation
            if (columnTypes[c] == "INT") {
                if (!isValidInt(input)) {
                    cout << "Error: '" << input << "' is not a valid integer. Row cancelled.\n";
                    rowValid = false;
                    break;
                }

                if (colNameLower == "status" && input != "0" && input != "1") {
                    cout << "Error: Status must be 0 or 1 only. Row cancelled.\n";
                    rowValid = false;
                    break;
                }
            }
            // TEXT validation
            else if (columnTypes[c] == "TEXT") {
                if (containsDigit(input)) {
                    cout << "Error: Numbers are not allowed in TEXT fields. Row cancelled.\n";
                    rowValid = false;
                    break;
                }
            }

            tempRow[c] = input;
        }

        if (rowValid) {
            for (int c = 0; c < cols; c++) {
                table[rows][c] = tempRow[c];
            }
            rows++;
            cout << "Row inserted successfully.\n";
        }

        if (rows >= MAX_ROWS) {
            cout << "Maximum row capacity reached.\n";
            break;
        }

        cout << "Do you want to insert another row? (Y/N): ";
        cin >> choice;
        cin.ignore();

        if (tolower(choice) != 'y') {
            keepAdding = false;
        }
    }

    // Final Output
    cout << "\nView Attendance Sheet: " << sheetName << " (CSV Mode)\n";
    cout << "--------------------------------------------------\n";
    displayCSV(table, rows, cols, columnNames);

    return 0;
}

// Helper: Integer Validation
bool isValidInt(const string& input) {
    if (input.empty()) return false;

    size_t start = (input[0] == '-') ? 1 : 0;
    if (start == 1 && input.length() == 1) return false;

    for (size_t i = start; i < input.length(); i++) {
        if (!isdigit(input[i])) return false;
    }
    return true;
}

// Helper: Detect digits in TEXT
bool containsDigit(const string& input) {
    for (char c : input) {
        if (isdigit(c)) {
            return true;
        }
    }
    return false;
}

// Helper: Convert string to lowercase
string toLowerCase(string str) {
    transform(str.begin(), str.end(), str.begin(), ::tolower);
    return str;
}

// Display CSV format
void displayCSV(string table[][MAX_COLUMNS], int rows, int cols, string columnNames[]) {
    for (int i = 0; i < cols; i++) {
        cout << columnNames[i] << (i < cols - 1 ? ", " : "");
    }
    cout << endl;

    for (int r = 0; r < rows; r++) {
        for (int c = 0; c < cols; c++) {
            cout << table[r][c] << (c < cols - 1 ? ", " : "");
        }
        cout << endl;
    }
}
