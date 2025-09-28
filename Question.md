# Daily Practice Questions: Python, NumPy & Pandas

## 🐍 Python Questions (50)

### Easy (1-15)
1. Write a function that takes a list of numbers and returns the sum of even numbers only.
2. Create a dictionary from two lists: one containing keys and another containing values.
3. Write a list comprehension to find all numbers divisible by 3 from 1 to 100.
4. Implement a function that counts the frequency of each character in a string.
5. Write a program to find the second largest number in a list without using built-in functions.
6. Create a function that removes duplicates from a list while preserving order.
7. Write a program to check if a string is a palindrome (ignore case and spaces).
8. Implement a function that flattens a nested list (one level deep).
9. Write a generator function that yields Fibonacci numbers up to n.
10. Create a function that groups a list of dictionaries by a specific key.
11. Write a program to find common elements between two lists.
12. Implement a function that converts a string to title case without using built-in methods.
13. Create a function that finds the longest word in a sentence.
14. Write a program to merge two sorted lists into one sorted list.
15. Implement a function that rotates a list by k positions to the right.

### Medium (16-35)
16. Create a decorator that measures the execution time of a function.
17. Write a context manager that handles file operations with automatic cleanup.
18. Implement a class for a simple bank account with deposit, withdraw, and balance methods.
19. Create a function that implements binary search on a sorted list.
20. Write a program that finds all permutations of a string using recursion.
21. Implement a LRU (Least Recently Used) cache using OrderedDict.
22. Create a function that validates email addresses using regex.
23. Write a program that implements a simple calculator using eval() safely.
24. Implement a function that finds the longest common subsequence between two strings.
25. Create a multi-threaded program that downloads multiple URLs concurrently.
26. Write a function that implements quicksort algorithm.
27. Create a class hierarchy for different types of vehicles with inheritance.
28. Implement a function that converts Roman numerals to integers.
29. Write a program that finds all anagrams of a word from a given list.
30. Create a function that implements a simple web scraper using requests and BeautifulSoup.
31. Implement a function that solves the "Two Sum" problem efficiently.
32. Write a program that creates a simple REST API using Flask.
33. Create a function that implements depth-first search on a graph.
34. Write a program that handles CSV file operations with error handling.
35. Implement a function that finds the majority element in an array.

### Hard (36-50)
36. Create a metaclass that automatically adds logging to all methods of a class.
37. Implement a thread-safe singleton pattern with lazy initialization.
38. Write a program that implements a basic MapReduce framework.
39. Create a function that solves Sudoku puzzles using backtracking.
40. Implement a custom ORM (Object-Relational Mapping) for SQLite.
41. Write a program that implements async/await for concurrent file processing.
42. Create a function that implements the A* pathfinding algorithm.
43. Implement a distributed task queue using multiprocessing.
44. Write a program that creates a simple compiler for arithmetic expressions.
45. Create a function that implements dynamic programming for the knapsack problem.
46. Implement a custom iterator that yields prime numbers efficiently.
47. Write a program that implements a basic blockchain structure.
48. Create a function that performs sentiment analysis using NLTK.
49. Implement a custom data structure that combines features of list and dict.
50. Write a program that implements a neural network from scratch using only basic Python.

---

## 🔢 NumPy Questions (50)

### Easy (1-15)
1. Create a 1D array with values from 0 to 9 and reshape it to 3x3.
2. Generate a 5x5 matrix with random integers between 1 and 100.
3. Create an array of zeros with shape (3, 4) and change its data type to int.
4. Find the maximum and minimum values in a 2D array along different axes.
5. Create a boolean mask to filter elements greater than 5 in an array.
6. Concatenate two 1D arrays horizontally and vertically.
7. Create an array with values from 10 to 50 with step 2.
8. Replace all negative values in an array with 0.
9. Find the indices of maximum values in each row of a 2D array.
10. Create a 3x3 identity matrix and multiply it with a random 3x3 matrix.
11. Calculate the mean, median, and standard deviation of a 1D array.
12. Create a structured array with fields for name (string) and age (int).
13. Sort a 2D array by the values in the second column.
14. Create a diagonal matrix from a 1D array.
15. Find unique values and their counts in an array.

### Medium (16-35)
16. Implement matrix multiplication without using np.dot or @ operator.
17. Create a function that normalizes an array to have zero mean and unit variance.
18. Find the k-nearest neighbors of a point in a 2D space using NumPy.
19. Implement a function that calculates the moving average of a 1D array.
20. Create a function that performs element-wise operations on arrays of different shapes using broadcasting.
21. Implement Principal Component Analysis (PCA) using NumPy.
22. Create a function that finds the intersection of multiple sorted arrays.
23. Implement a 2D convolution function using NumPy.
24. Create a function that calculates the Euclidean distance matrix between points.
25. Implement a function that performs one-hot encoding of categorical data.
26. Create a sliding window view of a 1D array without copying data.
27. Implement a function that calculates correlation coefficient between columns.
28. Create a function that performs linear interpolation on missing values.
29. Implement k-means clustering algorithm using only NumPy.
30. Create a function that calculates the Fast Fourier Transform (FFT) of a signal.
31. Implement a function that performs histogram equalization on image data.
32. Create a function that calculates gradients for backpropagation in neural networks.
33. Implement a function that performs non-maximum suppression in object detection.
34. Create a function that calculates the Singular Value Decomposition (SVD).
35. Implement a function that performs cross-correlation between two signals.

### Hard (36-50)
36. Implement a sparse matrix class using NumPy with basic operations.
37. Create a function that performs image filtering using custom kernels.
38. Implement the DBSCAN clustering algorithm using NumPy.
39. Create a function that calculates optical flow between two images.
40. Implement a Kalman filter for state estimation using NumPy.
41. Create a function that performs non-linear optimization using gradient descent.
42. Implement a Gaussian Mixture Model (GMM) using NumPy.
43. Create a function that performs Independent Component Analysis (ICA).
44. Implement a neural network layer with forward and backward propagation.
45. Create a function that performs spectral clustering on graph data.
46. Implement a particle filter for tracking using NumPy.
47. Create a function that performs super-resolution using bicubic interpolation.
48. Implement the t-SNE algorithm for dimensionality reduction.
49. Create a function that performs real-time signal processing with overlap-add method.
50. Implement a complete convolutional neural network layer with optimizations.

---

## 🐼 Pandas Questions (50)

### Easy (1-15)
1. Create a DataFrame from a dictionary and display basic information about it.
2. Read a CSV file and display the first 10 rows and basic statistics.
3. Filter rows in a DataFrame based on a condition (e.g., age > 25).
4. Select specific columns from a DataFrame and create a new one.
5. Sort a DataFrame by multiple columns in ascending and descending order.
6. Handle missing values by filling them with mean/median/mode.
7. Group data by a categorical column and calculate aggregate statistics.
8. Create a new column based on existing columns using arithmetic operations.
9. Find and remove duplicate rows from a DataFrame.
10. Convert data types of specific columns (string to datetime, object to numeric).
11. Use loc and iloc to select specific rows and columns.
12. Create a pivot table from a DataFrame.
13. Merge two DataFrames on a common column.
14. Calculate correlation between numeric columns.
15. Export DataFrame to different formats (CSV, Excel, JSON).

### Medium (16-35)
16. Perform advanced string operations on text columns (extract, replace, split).
17. Work with datetime data: parse dates, extract components, resample time series.
18. Handle categorical data: create categories, order them, and use them efficiently.
19. Implement custom aggregation functions with groupby operations.
20. Create multi-level index DataFrames and perform operations on them.
21. Handle large datasets: use chunking to process files larger than memory.
22. Perform window functions: rolling mean, expanding sum, etc.
23. Work with JSON data: normalize nested JSON into flat DataFrame.
24. Implement data validation: check for data quality issues and inconsistencies.
25. Create complex visualizations using pandas plotting capabilities.
26. Perform advanced merging: left, right, outer joins with multiple keys.
27. Work with missing data patterns: forward fill, backward fill, interpolation.
28. Implement custom data transformations using apply, map, and applymap.
29. Handle multi-file operations: concatenate multiple CSV files with different schemas.
30. Create and use custom business logic for data cleaning pipelines.
31. Perform advanced filtering using query() method and complex conditions.
32. Work with geographical data: handle coordinates, calculate distances.
33. Implement data anonymization techniques for sensitive information.
34. Create automated data quality reports with summary statistics.
35. Handle time zones in datetime operations across different regions.

### Hard (36-50)
36. Implement a complete ETL pipeline with error handling and logging.
37. Create a real-time data processing system using pandas with streaming data.
38. Build a recommendation engine using collaborative filtering with pandas.
39. Implement anomaly detection algorithms on time series data.
40. Create a data warehouse schema with fact and dimension tables.
41. Build a financial analysis tool with portfolio optimization.
42. Implement A/B testing framework with statistical significance testing.
43. Create a customer segmentation system using RFM analysis.
44. Build a fraud detection system using transaction data analysis.
45. Implement a supply chain optimization model with demand forecasting.
46. Create a social network analysis tool using pandas and graph theory.
47. Build a predictive maintenance system for industrial equipment.
48. Implement a credit scoring model with feature engineering.
49. Create a real estate price prediction system with market analysis.
50. Build a complete business intelligence dashboard with automated reporting.

---

## 📚 How to Use This List

### Daily Practice Schedule:
- **Day 1**: Python Q1, NumPy Q1, Pandas Q1
- **Day 2**: Python Q2, NumPy Q2, Pandas Q2
- And so on...

### Tips for Maximum Learning:
1. **Start Simple**: Begin with easy questions to build confidence
2. **Code Everything**: Don't just read - implement every solution
3. **Time Yourself**: Track how long each question takes
4. **Review Solutions**: After solving, research alternative approaches
5. **Document Learning**: Keep notes of new concepts discovered
6. **Build Portfolio**: Save your best solutions for showcasing skills
7. **Connect Concepts**: Look for relationships between Python, NumPy, and Pandas solutions

### Progression Strategy:
- **Week 1-5**: Focus on Easy questions (Days 1-15)
- **Week 6-12**: Tackle Medium questions (Days 16-35)  
- **Week 13-17**: Challenge yourself with Hard questions (Days 36-50)

### Additional Challenge:
After completing all 150 questions, try combining concepts:
- Use all three libraries in a single project
- Optimize solutions for performance
- Add error handling and edge cases
- Create unit tests for your functions

Good luck with your daily practice! 🚀