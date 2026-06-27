from memory.sqlite_memory import (
    initialize_database,
    save_conversation,
    get_last_query
)

# Create the database
initialize_database()

# Save a conversation
save_conversation(
    "David",
    "I have a billing issue."
)

# Retrieve the latest conversation
last_query = get_last_query("David")

print("Previous Query:")
print(last_query)
