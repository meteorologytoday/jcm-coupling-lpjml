import numpy as np
from pycoupler import LPJmLConfig, LPJmLCoupler, run_lpjml

# 1. SETUP: Load and modify the LPJmL configuration
# This reads your standard lpjml.jsn file
config = LPJmLConfig("lpjml.jsn")

# Ensure coupling is enabled in the config
# You can also specify which variables to exchange (e.g., 'harvest', 'landuse')
config.set_coupling(True)
config.write("coupled_config.json")

# 2. EXECUTION: Start the LPJmL model
# LPJmL will start and wait at the first coupling year for a socket connection
# Note: You might run this in a separate process or via run_lpjml
process = run_lpjml("coupled_config.json", wait=False)

# 3. COUPLING LOOP: Use the LPJmLCoupler to exchange data
start_year = 1901
end_year = 2000

# The coupler handles the socket communication (usually on port 2222 by default)
with LPJmLCoupler(config) as coupler:
    for year in range(start_year, end_year + 1):
        print(f"Processing year: {year}")
        
        # --- RECEIVE DATA FROM LPJML ---
        # This blocks until LPJmL finishes the year and sends its outputs
        # Returns an xarray-based object or dictionary of variables
        annual_output = coupler.get_data()
        
        # Example: Accessing a variable (e.g., harvest of a specific crop)
        harvest = annual_output['harvest']
        
        # --- PYTHON LOGIC (e.g., Agent-Based Model) ---
        # Calculate new inputs based on LPJmL outputs
        # For example, if harvest was low, change land use patterns
        new_landuse_data = harvest * 1.05  # Placeholder for complex logic
        
        # --- SEND DATA TO LPJML ---
        # Send the updated data back to LPJmL for the NEXT year's simulation
        coupler.send_data({'landuse': new_landuse_data})

print("Coupled run finished successfully.")
