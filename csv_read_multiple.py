import pandas as pd
import glob  

input_files = glob.glob('csv_reading/*.csv')  
output_file = 'final_filtered_combined.csv'
search_value = "powder coating"
chunksize = 100000
first_write = True  # to write header only once

for file in input_files:
    print(f'Processing {file}...')
    for chunk in pd.read_csv(file, chunksize=chunksize):
        # Filter rows containing the value (case-insensitive, partial match)
        filtered_chunk = chunk[chunk.apply(
            lambda row: row.astype(str).str.lower().str.contains(search_value.lower()).any(),
            axis=1
        )]
        if not filtered_chunk.empty:
            # Append filtered rows to the output CSV
            filtered_chunk.to_csv(output_file, mode='a', index=False, header=first_write)
            first_write = False  # only write header for first write

print(f'All matching rows from {len(input_files)} files have been saved to {output_file}')
