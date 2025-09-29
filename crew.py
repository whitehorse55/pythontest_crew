def estimate_crew(volume_cuft, bulky_count, stair_flights, long_distance):
    crew = 2

    # Rule: volume over 480
    if volume_cuft > 480:
        crew += 1

    # Rule: for every 2 bulky items
    crew += bulky_count // 2

    # Rule: 3 or more stair flights
    if stair_flights >= 3:
        crew += 1

    # Rule: long distance carry
    if long_distance:
        crew += 1

    return crew

# Test the function
result = estimate_crew(550, 3, 2, False)
print("Estimated crew size:", result)
/// result = 4
