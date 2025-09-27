# Submission Verification

## Mandatory Requirements
- [x] **Single CSV file** with 982 rows containing Date, GHI, PR columns
- [x] **Single preprocessing function** in Python code
- [x] **Single visualization function** in Python code  
- [x] **Red line**: 30-day moving average of PR
- [x] **Dark green line**: Budget line reducing by 0.8 percentage points yearly
- [x] **Color-coded scatter**: Navy (<2), Light blue (2-4), Orange (4-6), Brown (>6)
- [x] **Points above budget** calculation displayed
- [x] **Statistics** in bottom-right corner (7-day, 30-day, etc. averages)

## Bonus Features have been Implemented
- [x] Date range filtering via command line arguments
- [x] Custom output file naming
- [x] Professional code organization and documentation

## Verification pf Data
- Rows in combined data: 982 
- Date range: 2019-07-01 to 2022-03-24  
- Budget values: 73.9% → 73.1% → 72.3% 
- Points above budget: 487/982 (49.6%) 

## Quality-Assurance
- Code is readable and well-commented ✓
- Error handling for missing files ✓
- Handles multiple file naming conventions ✓
- Professional visualization output ✓