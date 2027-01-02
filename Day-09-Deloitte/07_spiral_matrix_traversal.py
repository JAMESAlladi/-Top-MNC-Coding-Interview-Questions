
# Company: Deloitte (Interview Practice)
# Day 09 - Question 07
# Question: Spiral Matrix Traversal
# Difficulty: Medium

import random


# Helper Function:
# Validate Rectangular Matrix
def validate_matrix(matrix):

    if not matrix:
        return 0, 0

    rows = len(matrix)
    cols = len(matrix[0])

    if any(len(row) != cols for row in matrix):

        raise ValueError(
            "Matrix must be rectangular"
        )

    return rows, cols


# Method 1: Boundary Traversal
# Recommended Interview Approach
def spiral_order(matrix):

    rows, cols = validate_matrix(matrix)

    result = []

    top = 0
    bottom = rows - 1
    left = 0
    right = cols - 1

    while top <= bottom and left <= right:

        # Traverse left to right
        for col in range(left, right + 1):

            result.append(matrix[top][col])

        top += 1

        # Traverse top to bottom
        for row in range(top, bottom + 1):

            result.append(matrix[row][right])

        right -= 1

        # Traverse right to left
        if top <= bottom:

            for col in range(right, left - 1, -1):

                result.append(matrix[bottom][col])

            bottom -= 1

        # Traverse bottom to top
        if left <= right:

            for row in range(bottom, top - 1, -1):

                result.append(matrix[row][left])

            left += 1

    return result


# Method 2: Visited Matrix Simulation
def spiral_order_visited(matrix):

    rows, cols = validate_matrix(matrix)

    if rows == 0 or cols == 0:
        return []

    visited = [
        [False] * cols
        for _ in range(rows)
    ]

    directions = [
        (0, 1),
        (1, 0),
        (0, -1),
        (-1, 0)
    ]

    result = []

    row = 0
    col = 0
    direction = 0

    for _ in range(rows * cols):

        result.append(matrix[row][col])

        visited[row][col] = True

        dr, dc = directions[direction]

        next_row = row + dr
        next_col = col + dc

        if (
            not 0 <= next_row < rows
            or not 0 <= next_col < cols
            or visited[next_row][next_col]
        ):

            direction = (direction + 1) % 4

            dr, dc = directions[direction]

            next_row = row + dr
            next_col = col + dc

        row = next_row
        col = next_col

    return result


# Method 3: Matrix Rotation
def spiral_order_rotation(matrix):

    validate_matrix(matrix)

    values = [row.copy() for row in matrix]

    result = []

    while values and values[0]:

        result.extend(values.pop(0))

        if values:

            values = [
                list(row)
                for row in zip(*values)
            ][::-1]

    return result


# Method 4: Recursive Boundary Traversal
def spiral_order_recursive(matrix):

    rows, cols = validate_matrix(matrix)

    result = []

    def traverse(top, bottom, left, right):

        if top > bottom or left > right:
            return

        for col in range(left, right + 1):

            result.append(matrix[top][col])

        for row in range(top + 1, bottom + 1):

            result.append(matrix[row][right])

        if top < bottom:

            for col in range(right - 1, left - 1, -1):

                result.append(matrix[bottom][col])

        if left < right:

            for row in range(bottom - 1, top, -1):

                result.append(matrix[row][left])

        traverse(
            top + 1,
            bottom - 1,
            left + 1,
            right - 1
        )

    traverse(0, rows - 1, 0, cols - 1)

    return result


# Method 5: Spiral Coordinate Generator
def spiral_coordinates(rows, cols):

    if rows < 0 or cols < 0:

        raise ValueError(
            "Dimensions cannot be negative"
        )

    top = 0
    bottom = rows - 1
    left = 0
    right = cols - 1

    while top <= bottom and left <= right:

        for col in range(left, right + 1):

            yield top, col

        top += 1

        for row in range(top, bottom + 1):

            yield row, right

        right -= 1

        if top <= bottom:

            for col in range(right, left - 1, -1):

                yield bottom, col

            bottom -= 1

        if left <= right:

            for row in range(bottom, top - 1, -1):

                yield row, left

            left += 1


def spiral_order_generator(matrix):

    rows, cols = validate_matrix(matrix)

    return [
        matrix[row][col]
        for row, col in spiral_coordinates(rows, cols)
    ]


# Method 6: Layer-by-Layer Traversal
def spiral_order_layers(matrix):

    rows, cols = validate_matrix(matrix)

    result = []

    layers = (min(rows, cols) + 1) // 2

    for layer in range(layers):

        top = layer
        bottom = rows - layer - 1
        left = layer
        right = cols - layer - 1

        for col in range(left, right + 1):

            result.append(matrix[top][col])

        for row in range(top + 1, bottom + 1):

            result.append(matrix[row][right])

        if top < bottom:

            for col in range(right - 1, left - 1, -1):

                result.append(matrix[bottom][col])

        if left < right:

            for row in range(bottom - 1, top, -1):

                result.append(matrix[row][left])

    return result


# Additional Function:
# Anticlockwise Spiral Traversal
def spiral_order_anticlockwise(matrix):

    rows, cols = validate_matrix(matrix)

    if rows == 0 or cols == 0:
        return []

    transposed = [
        list(row)
        for row in zip(*matrix)
    ]

    return spiral_order(transposed)


# Additional Function:
# Generate Spiral Matrix
def generate_spiral_matrix(rows, cols=None):

    if cols is None:
        cols = rows

    if rows < 0 or cols < 0:

        raise ValueError(
            "Dimensions cannot be negative"
        )

    matrix = [
        [0] * cols
        for _ in range(rows)
    ]

    for number, (row, col) in enumerate(
        spiral_coordinates(rows, cols),
        start=1
    ):

        matrix[row][col] = number

    return matrix


# Additional Function:
# Reverse Spiral Order
def reverse_spiral_order(matrix):

    result = spiral_order(matrix)

    result.reverse()

    return result


# Additional Function:
# Find Spiral Traversal Indices
def spiral_indices(matrix):

    rows, cols = validate_matrix(matrix)

    return list(
        spiral_coordinates(rows, cols)
    )


# Additional Function:
# Find Sum of Boundary Elements
def boundary_sum(matrix):

    rows, cols = validate_matrix(matrix)

    if rows == 0 or cols == 0:
        return 0

    total = 0

    for row in range(rows):

        for col in range(cols):

            if (
                row == 0
                or row == rows - 1
                or col == 0
                or col == cols - 1
            ):

                total += matrix[row][col]

    return total


# Additional Function:
# Calculate Number of Spiral Layers
def count_spiral_layers(matrix):

    rows, cols = validate_matrix(matrix)

    return (min(rows, cols) + 1) // 2


# Additional Function:
# Find Elements in Each Spiral Layer
def spiral_layer_elements(matrix):

    rows, cols = validate_matrix(matrix)

    layers = [
        []
        for _ in range(
            count_spiral_layers(matrix)
        )
    ]

    for row, col in spiral_coordinates(rows, cols):

        layer = min(
            row,
            col,
            rows - row - 1,
            cols - col - 1
        )

        layers[layer].append(matrix[row][col])

    return layers


# Additional Function:
# Display Matrix Details
def spiral_details(matrix):

    rows, cols = validate_matrix(matrix)

    result = spiral_order(matrix)

    return {
        "rows": rows,
        "columns": cols,
        "total_elements": rows * cols,
        "spiral_order": result,
        "reverse_spiral_order": result[::-1],
        "layer_count": count_spiral_layers(matrix),
        "layers": spiral_layer_elements(matrix),
        "boundary_sum": boundary_sum(matrix),
        "total_sum": sum(result)
    }


# Additional Function:
# Record Algorithm Steps
def spiral_steps(matrix):

    rows, cols = validate_matrix(matrix)

    steps = []

    for step, (row, col) in enumerate(
        spiral_coordinates(rows, cols),
        start=1
    ):

        steps.append({
            "step": step,
            "row": row,
            "column": col,
            "value": matrix[row][col],
            "layer": min(
                row,
                col,
                rows - row - 1,
                cols - col - 1
            ) + 1
        })

    return steps


# Sample Inputs and Outputs
if __name__ == "__main__":

    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    print("Original Matrix:")

    for row in matrix:
        print(row)

    print("\nBoundary Traversal:",
          spiral_order(matrix))

    print("Visited Matrix:",
          spiral_order_visited(matrix))

    print("Rotation Approach:",
          spiral_order_rotation(matrix))

    print("Recursive Approach:",
          spiral_order_recursive(matrix))

    print("Generator Approach:",
          spiral_order_generator(matrix))

    print("Layer Approach:",
          spiral_order_layers(matrix))

    print("Anticlockwise Spiral:",
          spiral_order_anticlockwise(matrix))

    print("Reverse Spiral:",
          reverse_spiral_order(matrix))

    print("Spiral Indices:",
          spiral_indices(matrix))

    print("Boundary Sum:",
          boundary_sum(matrix))

    print("Number of Layers:",
          count_spiral_layers(matrix))

    print("Layer Elements:",
          spiral_layer_elements(matrix))

    print("Matrix Details:",
          spiral_details(matrix))

    print("\nGenerated Spiral Matrix:")

    for row in generate_spiral_matrix(3):
        print(row)

    print("\nAlgorithm Steps:")

    for step in spiral_steps(matrix):
        print(step)


    # Test Cases
    test_cases = [
        ([], []),

        ([[]], []),

        ([[], []], []),

        ([[5]], [5]),

        ([[1, 2, 3, 4]], [1, 2, 3, 4]),

        ([[1], [2], [3]], [1, 2, 3]),

        (
            [[1, 2], [3, 4]],
            [1, 2, 4, 3]
        ),

        (
            [[1, 2, 3], [4, 5, 6]],
            [1, 2, 3, 6, 5, 4]
        ),

        (
            [[1, 2], [3, 4], [5, 6]],
            [1, 2, 4, 6, 5, 3]
        ),

        (
            [[1, 2, 3],
             [4, 5, 6],
             [7, 8, 9]],
            [1, 2, 3, 6, 9, 8, 7, 4, 5]
        ),

        (
            [[1, 2, 3, 4],
             [5, 6, 7, 8],
             [9, 10, 11, 12]],
            [1, 2, 3, 4, 8, 12,
             11, 10, 9, 5, 6, 7]
        ),

        (
            [[1, 2, 3, 4],
             [5, 6, 7, 8],
             [9, 10, 11, 12],
             [13, 14, 15, 16]],
            [1, 2, 3, 4, 8, 12, 16,
             15, 14, 13, 9, 5, 6, 7, 11, 10]
        ),

        (
            [[-1, -2], [-3, -4]],
            [-1, -2, -4, -3]
        ),

        (
            [[7, 7], [7, 7]],
            [7, 7, 7, 7]
        ),

        (
            [[0, 0, 0], [0, 0, 0]],
            [0, 0, 0, 0, 0, 0]
        )
    ]


    # Test All Six Traversal Methods
    methods = (
        spiral_order,
        spiral_order_visited,
        spiral_order_rotation,
        spiral_order_recursive,
        spiral_order_generator,
        spiral_order_layers
    )

    for method in methods:

        for values, expected in test_cases:

            original = [
                row.copy()
                for row in values
            ]

            assert method(values) == expected, (
                method.__name__,
                values,
                expected
            )

            # Verify input is unchanged
            assert values == original


    # Anticlockwise Traversal Tests
    assert spiral_order_anticlockwise(matrix) == [
        1, 4, 7, 8, 9, 6, 3, 2, 5
    ]

    assert spiral_order_anticlockwise(
        [[1, 2, 3]]
    ) == [1, 2, 3]

    assert spiral_order_anticlockwise([]) == []


    # Spiral Matrix Generation Tests
    assert generate_spiral_matrix(3) == [
        [1, 2, 3],
        [8, 9, 4],
        [7, 6, 5]
    ]

    assert generate_spiral_matrix(2, 3) == [
        [1, 2, 3],
        [6, 5, 4]
    ]

    assert generate_spiral_matrix(1) == [[1]]

    assert generate_spiral_matrix(0) == []


    # Reverse Spiral Tests
    assert reverse_spiral_order(matrix) == [
        5, 4, 7, 8, 9, 6, 3, 2, 1
    ]

    assert reverse_spiral_order([]) == []


    # Coordinate Tests
    assert spiral_indices(matrix) == [
        (0, 0),
        (0, 1),
        (0, 2),
        (1, 2),
        (2, 2),
        (2, 1),
        (2, 0),
        (1, 0),
        (1, 1)
    ]

    assert spiral_indices([]) == []


    # Boundary Sum Tests
    assert boundary_sum(matrix) == 40

    assert boundary_sum([[1, 2, 3]]) == 6

    assert boundary_sum([[5]]) == 5

    assert boundary_sum([]) == 0


    # Layer Tests
    assert count_spiral_layers(matrix) == 2

    assert count_spiral_layers([[1, 2]]) == 1

    assert count_spiral_layers([]) == 0

    assert spiral_layer_elements(matrix) == [
        [1, 2, 3, 6, 9, 8, 7, 4],
        [5]
    ]


    # Details Tests
    details = spiral_details(matrix)

    assert details["rows"] == 3

    assert details["columns"] == 3

    assert details["total_elements"] == 9

    assert details["layer_count"] == 2

    assert details["boundary_sum"] == 40

    assert details["total_sum"] == 45


    # Algorithm Steps Tests
    steps = spiral_steps(matrix)

    assert len(steps) == 9

    assert steps[0]["value"] == 1

    assert steps[-1]["value"] == 5

    assert steps[-1]["layer"] == 2

    assert spiral_steps([]) == []


    # Invalid Matrix Tests
    invalid_matrices = [
        [[1, 2], [3]],
        [[1], [2, 3]],
        [[], [1]]
    ]

    for method in methods:

        for values in invalid_matrices:

            try:

                method(values)

            except ValueError:

                pass

            else:

                raise AssertionError(
                    "Expected ValueError"
                )


    # Invalid Dimension Tests
    for dimensions in [(-1, 3), (3, -1)]:

        try:

            generate_spiral_matrix(*dimensions)

        except ValueError:

            pass

        else:

            raise AssertionError(
                "Expected ValueError"
            )


    # Randomized Test Cases
    rng = random.Random(42)

    for _ in range(100):

        rows = rng.randint(1, 10)

        cols = rng.randint(1, 10)

        values = [
            [
                rng.randint(-100, 100)
                for _ in range(cols)
            ]
            for _ in range(rows)
        ]

        expected = spiral_order_visited(values)

        for method in methods:

            assert method(values) == expected

        assert len(expected) == rows * cols

        coordinates = spiral_indices(values)

        assert len(set(coordinates)) == rows * cols

        assert sorted(expected) == sorted(
            number
            for row in values
            for number in row
        )

        generated = generate_spiral_matrix(
            rows,
            cols
        )

        assert spiral_order(generated) == list(
            range(1, rows * cols + 1)
        )


    # Large Matrix Test
    large_matrix = generate_spiral_matrix(200, 300)

    assert spiral_order(large_matrix) == list(
        range(1, 60001)
    )

    assert len(spiral_indices(large_matrix)) == 60000

    print("\nAll test cases passed!")


# Algorithm Explanation:
# Boundary Traversal
#
# Step 1: Initialize four boundaries:
#         top, bottom, left and right.
#
# Step 2: Traverse the top row from left to right.
#         Increment top.
#
# Step 3: Traverse the right column downward.
#         Decrement right.
#
# Step 4: If a row remains, traverse the bottom
#         row from right to left.
#         Decrement bottom.
#
# Step 5: If a column remains, traverse the left
#         column from bottom to top.
#         Increment left.
#
# Step 6: Repeat until boundaries cross.
#
# Step 7: Return the collected elements.


# Complexity Analysis:
#
# m = number of rows
# n = number of columns
# k = min(m, n)
#
# For nonempty matrices:
#
# Boundary Traversal:
# Time: O(m * n)
# Auxiliary Space: O(1)
#
# Visited Matrix:
# Time: O(m * n)
# Auxiliary Space: O(m * n)
#
# Matrix Rotation:
# Time: O(m * n * k)
# Auxiliary Space: O(m * n)
#
# Recursive Traversal:
# Time: O(m * n)
# Auxiliary Space: O(k)
# Due to recursion stack.
#
# Coordinate Generator:
# Time: O(m * n)
# Auxiliary Space: O(1)
#
# Layer Traversal:
# Time: O(m * n)
# Auxiliary Space: O(1)
#
# Anticlockwise Traversal:
# Time: O(m * n)
# Auxiliary Space: O(m * n)
# Due to transposed matrix.
#
# Spiral Matrix Generation:
# Time: O(m * n)
# Auxiliary Space: O(1)
# Excluding generated matrix.
#
# Algorithm Steps:
# Time: O(m * n)
# Returned Trace Space: O(m * n)
#
# Matrix validation requires O(m) time
# and O(1) auxiliary space.
#
# Output storage is excluded from
# auxiliary space calculations.


# Assumptions:
# Input is a rectangular list of lists.
# Square and rectangular matrices are supported.
# Negative values and duplicates are supported.
# Empty matrices return an empty list.
# Irregular matrices raise ValueError.
# Traversal begins at the top-left corner.
# Default traversal is clockwise.
# Original input is not modified.


# Recommended Interview Approach:
# Boundary Traversal
# Time Complexity: O(m * n)
# Auxiliary Space: O(1)
