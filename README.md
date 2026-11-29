# Python Change Impact Analyzer

A Python-based tool for analyzing the impact of source code changes between two versions of a software project. The system compares Python functions, identifies changes, extracts function dependencies, builds dependency graphs, and analyzes the potential impact of modified functions.

## Project Overview

Software projects evolve continuously, and even small code modifications can affect multiple functions across a system. Identifying these dependencies manually can be difficult, especially in large projects.

**Python Change Impact Analyzer** aims to simplify this process by automatically analyzing two versions of a Python project (old and new), detecting function-level changes, and visualizing function dependencies to help developers understand which parts of the code may be affected.

The project is developed as an academic Software Engineering project.

## Key Features

- **Project Reading:** Recursively reads Python source files from project directories.
- **Function Extraction:** Extracts function definitions, including class methods, nested functions, and asynchronous functions.
- **Change Detection:** Identifies:
  - Added functions
  - Removed functions
  - Modified functions
  - Unchanged functions
- **Dependency Analysis:** Extracts function calls and identifies relationships between functions.
- **Dependency Graph:** Builds a directed graph representing function dependencies using NetworkX.
- **Impact Analysis:** Identifies direct and indirect impacts of changed functions using graph traversal.
- **Graph Visualization:** Displays function dependency relationships visually.
- **Graphical User Interface:** Provides a desktop interface for selecting project versions and viewing analysis results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Tkinter | Desktop graphical user interface |
| AST | Python source code parsing and analysis |
| NetworkX | Dependency graph construction |
| Matplotlib | Graph visualization |
| Pytest | Automated testing |

## Project Structure

```text
ChangeImpactAnalyzer/
│
├── main.py
├── requirements.txt
├── README.md
│
├── src/
│   ├── __init__.py
│   ├── project_reader.py
│   ├── function_extractor.py
│   ├── change_detector.py
│   ├── dependency_analyzer.py
│   ├── dependency_graph.py
│   ├── impact_analyzer.py
│   ├── project_analyzer.py
│   ├── report_generator.py
│   └── app.py
│
├── tests/
│   ├── test_project_reader.py
│   ├── test_function_extractor.py
│   ├── test_change_detector.py
│   ├── test_dependency_analyzer.py
│   ├── test_dependency_graph.py
│   ├── test_impact_analyzer.py
│   └── test_project_analyzer.py
│
└── sample_projects/
    ├── old_project/
    └── new_project/
```

*Note: The structure above describes the intended project organization. Some components, such as the report generator, may still be under development.*

## How It Works

The analysis process consists of the following stages:

1. **Input Selection:** The user selects the old and new project directories.
2. **Source Code Reading:** The system reads Python files from both directories.
3. **Function Extraction:** The AST parser extracts function definitions and their structural information.
4. **Change Detection:** The system compares functions between the two versions.
5. **Dependency Extraction:** Function calls are analyzed to identify dependencies.
6. **Graph Construction:** A directed dependency graph is generated.
7. **Impact Analysis:** Direct and indirect dependencies of changed functions are identified.
8. **Visualization:** The results are presented through the graphical interface and dependency graph.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/LINDA-FARAJ/ChangeImpactAnalyzer.git
cd ChangeImpactAnalyzer
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Environment

**Windows CMD:**

```cmd
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the graphical interface using:

```bash
python main.py
```

Then:

1. Select the old project directory.
2. Select the new project directory.
3. Click **Analyze Projects**.
4. Review the detected function changes.
5. Explore the function dependency graph.

## Running Tests

The project uses Pytest for automated unit and integration testing.

Run all tests:

```bash
python -m pytest -v
```

Run a specific test module:

```bash
python -m pytest tests/test_change_detector.py -v
```

## Current Implementation Status

The following core components have been implemented and tested:

- Project Reader
- Function Extractor
- Change Detector
- Dependency Analyzer
- Dependency Graph Builder
- Impact Analyzer
- Project Analyzer
- Basic Tkinter GUI

**Current test status:** 47 tests passed.

## Current Limitations

- Dependency resolution currently focuses on function calls within the same Python source file.
- Cross-file dependency resolution through imports is not fully implemented.
- Change detection is based on structural AST comparison rather than semantic equivalence.
- The impact analysis currently depends on the dependencies successfully extracted by the analyzer.

## Future Improvements

- Implement cross-file dependency resolution.
- Improve dependency detection for imported functions and class methods.
- Add more advanced impact analysis and risk assessment.
- Generate downloadable analysis reports.
- Improve graph visualization for large projects.
- Support additional programming languages.
- Add code change metrics and impact prioritization.

## Academic Context

This project was developed as part of a Software Engineering academic project to demonstrate the application of static code analysis, Abstract Syntax Trees (AST), dependency graphs, and graph traversal algorithms in software change impact analysis.

## License

This project is intended for educational and research purposes. A formal open-source license can be added when the repository's licensing terms are decided.
