# Company Data Matcher

A professional Python tool designed to match companies across two datasets using advanced name normalization and location overlap analysis.

## 🚀 Quick Start (Docker)
The easiest way to run the project and see the results:
1. Ensure you have **Docker** and **Docker Compose** installed.
2. Place your datasets into the `data/` folder.
3. Create a `.env` file (copy from `.env.example`).
4. Run:
   ```bash
   docker-compose up --build
   ```
The result will be available in `output/merged_result.csv`.

# Documentation: Company Data Matching Task

## 1. Matching Approach
To achieve high-quality results, I used a deterministic matching strategy:
- **Grouping**: I grouped records by company name to handle entities with multiple physical locations.
- **Name-Based Join**: I used Dataset 1 as the base and performed a "Left Join" with Dataset 2 using normalized company names as the primary key.
- **Location Validation**: After matching by name, I compared lists of normalized addresses to identify exact overlaps between companies.

## 2. Data Quality Issues Found
During the analysis of the provided datasets, I identified several issues:
- **Padding in Dataset 2**: Many string fields contained excessive trailing whitespaces.
- **Suffix Variations**: Companies used different legal endings (e.g., "Ltd", "Limited", "Inc.*") across datasets.
- **Inconsistent Address Formatting**: Differences in how unit numbers and street types were recorded.
- **Postal Code Discrepancies**: Use of spaces vs. no spaces in postal codes.

## 3. Normalization & Transformations Applied
The following transformations were performed to unify the data:
- **Lowercase Conversion**: All strings were converted to lowercase to ensure case-insensitive matching.
- **Legal Suffix Removal**: Common business suffixes were stripped to create a "clean" name key.
- **Address Canonicalization**: Street types were standardized (e.g., "Street" to "st") and all non-alphanumeric characters (spaces, dots, dashes) were removed to create a unique comparison string.
- **List Aggregation**: Locations for each company were aggregated into a semicolon-separated list for the final report.

## 4. Calculated Metrics
The performance of the matching algorithm is as follows:
- **Match Rate**: 42.79% (Percentage of Dataset 1 companies found in Dataset 2).
- **Unmatched Records**: 70.22% (Overall percentage of unique companies with no match).
- **One-to-many Matches**: 3.28% (Companies with multiple matching entries).

## Project Structure

```text
company-matcher/
├── data/               # Input datasets (ignored by Git)
│   └── .gitkeep        # Preserves directory structure
├── output/             # Processed results
│   └── merged_result.csv # Final matching report
├── src/                # Source code modules
│   ├── __init__.py     # Python package marker
│   ├── cleaner.py      # String normalization logic
│   ├── data_loader.py  # CSV and Env loading
│   ├── matcher.py      # Core matching algorithm
│   └── metrics.py      # KPI calculation logic
├── .dockerignore       # Files excluded from Docker build
├── .gitignore          # Files excluded from Git version control
├── .env.example        # Environment variables template
├── Dockerfile          # Container build instructions
├── docker-compose.yml  # Docker service configuration
├── main.py             # Application entry point
├── requirements.txt    # Project dependencies
└── README.md           # Project documentation
