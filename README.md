Student_manager.py

A lightweight CLI application built in Python that serves as a stateful, dictionary-backed data management system for student records.

1. Dynamic Data Storage: Utilizes a core Python dictionary (student = {}) to dynamically store student names as unique keys mapped to their numerical grade values.
2. Persistent Runtime Loop: Employs an infinite status loop (while True) featuring an interactive 4-option menu layout for adding records, viewing data sets, evaluating grades, and triggering a graceful exit break.
3. Conditional Grade Evaluation: Implements business-logic checks during query inputs to automatically read performance data, mathematically evaluate scores against a default benchmark (marks >= 40), and output binary pass/fail results.
4. Data State Validation: Contains defensive programming logic to handle edge cases, such as warning the user if they try to view records before any data exists, processing entries not found in the collection, or catching invalid menu inputs.
