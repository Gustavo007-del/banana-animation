# Example Task Directive

## Goal
Process a list of URLs and extract key information for analysis.

## Inputs
- `urls.txt`: Text file containing one URL per line
- `output_format`: Desired output format (json, csv, or google_sheet)

## Tools/Scripts to Use
- `execution/scrape_single_site.py`: For individual URL scraping
- `execution/batch_processor.py`: For processing multiple URLs
- `execution/export_to_google_sheets.py`: For Google Sheets output

## Outputs
- Processed data in specified format
- Error log for failed URLs
- Summary report with statistics

## Edge Cases
- Rate limiting: Implement delays between requests
- Timeout: Set 30-second timeout per URL
- Invalid URLs: Skip and log
- Blocked sites: Try alternative user agents

## Execution Steps
1. Validate input file exists
2. Read URLs from input file
3. Process each URL with appropriate script
4. Handle errors gracefully
5. Export results in requested format
6. Generate summary report

## Notes
- Use .tmp/ directory for intermediate files
- Check for existing tools before creating new ones
- Update this directive with any API constraints discovered
