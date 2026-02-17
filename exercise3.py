try:
    response = 10 / 0   # This will cause an error

except:
    print("API Connection failed. Retrying in 5 seconds...")

finally:
    print("Cleaning up connection...")
