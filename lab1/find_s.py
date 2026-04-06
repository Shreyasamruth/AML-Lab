import csv

def load_csv(filename):
    try:
        with open(filename, "r") as file:
            lines = csv.reader(file)
            dataset = list(lines)
            # Exclude header row and empty rows
            dataset = [row for row in dataset[1:] if row]
            return dataset
    except FileNotFoundError:
        print(f"Error: Could not find the file '{filename}'.")
        return []

def find_s_algorithm(dataset):
    if not dataset:
        return
        
    # Number of attributes (excluding the class label at the end)
    num_attributes = len(dataset[0]) - 1
    
    # Initialize the specific hypothesis with the first positive example
    hypothesis = None
    for row in dataset:
        # Check if the class label for the example is 'yes'
        if row[-1].strip().lower() == "yes":
            hypothesis = row[:-1]
            break
            
    if hypothesis is None:
        print("No positive examples found in the dataset.")
        return
        
    print(f"Step 0 - Initial Hypothesis (H0): {hypothesis}")
    
    # Iterate through all data points
    for i in range(len(dataset)):
        example = dataset[i]
        attributes = example[:-1]
        target = example[-1].strip().lower()
        
        # For Find-S, we only update the hypothesis if the example is positive ('yes')
        if target == "yes":
            for j in range(num_attributes):
                # If the attribute in the example differs from the hypothesis, generalize it to '?'
                if hypothesis[j] != '?' and hypothesis[j] != attributes[j]:
                    hypothesis[j] = '?'
                    
        print(f"Step {i + 1} - Hypothesis (H{i + 1}): {hypothesis}")
        
    print(f"\nThe Final Specific Hypothesis is: {hypothesis}")

if __name__ == "__main__":
    csv_file_path = "tennis.csv"
    print(f"Processing data from: {csv_file_path}\n")
    
    data = load_csv(csv_file_path)
    find_s_algorithm(data)
