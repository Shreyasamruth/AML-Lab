import csv

def load_csv(filename):
    try:
        with open(filename, 'r') as file:
            reader = csv.reader(file)
            data = list(reader)
            # exclude header and empty rows
            dataset = [row for row in data[1:] if row]
            return dataset
    except FileNotFoundError:
        print(f"Error: Could not find the file '{filename}'.")
        return []

def candidate_elimination(dataset):
    if not dataset:
        return
        
    # Extract features (concepts) and labels (target)
    concepts = [row[:-1] for row in dataset]
    target = [row[-1].strip() for row in dataset]
    
    num_attributes = len(concepts[0])
    
    # Initialize the specific hypothesis (S0)
    # Finding the first positive example to initialize specific_h
    specific_h = None
    for i in range(len(target)):
        if target[i].lower() == 'yes':
            specific_h = concepts[i].copy()
            break
            
    if specific_h is None:
        print("No positive examples found.")
        return
        
    # Initialize the general hypothesis (G0)
    general_h = [['?' for _ in range(num_attributes)] for _ in range(num_attributes)]
    
    print("Initialization:")
    print("Specific Hypothesis S0:", specific_h)
    print("General Hypothesis G0:", general_h)
    print("\n" + "=" * 50)
    
    # Process each instance
    for i in range(len(concepts)):
        print(f"\nStep {i + 1} - Instance: {concepts[i]} | Target: {target[i]}")
        
        # If it's a Positive Example:
        if target[i].lower() == 'yes':
            for x in range(num_attributes):
                # If specific attribute mismatches the new concept, generalize to '?'
                if concepts[i][x] != specific_h[x]:
                    specific_h[x] = '?'
                    general_h[x][x] = '?'
                    
        # If it's a Negative Example:
        elif target[i].lower() == 'no':
            for x in range(num_attributes):
                # If specific attribute mismatches the negative concept, specialize G
                if concepts[i][x] != specific_h[x]:
                    general_h[x][x] = specific_h[x]
                else:
                    general_h[x][x] = '?'
                    
        print(f"Specific Hypothesis S{i + 1} : {specific_h}")
        print(f"General Hypothesis  G{i + 1} : {general_h}")

    # Remove completely general hypotheses `['?', '?', '?', '?']` from general_h
    completely_general = ['?' for _ in range(num_attributes)]
    final_general_h = [h for h in general_h if h != completely_general]
    
    print("\n" + "=" * 50)
    print("Final Specific Hypothesis  (S) :", specific_h)
    print("Final General Hypothesis   (G) :", final_general_h)


if __name__ == "__main__":
    csv_file_path = "PlayTennis.csv"
    print(f"Loading data from: {csv_file_path}\n")
    
    data = load_csv(csv_file_path)
    candidate_elimination(data)
