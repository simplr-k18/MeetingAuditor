import duckdb
import chromadb
import uuid
from datetime import datetime

class MemorySystem:
    def __init__(self):
        # 1. Initialize the 'Left Brain' (DuckDB for SQL)
        # We use a persistent file located in the 'db' folder
        self.sql_db = duckdb.connect("db/meetings.duckdb")
        self._init_sql_tables()

        # 2. Initialize the 'Right Brain' (ChromaDB for Vectors)
        # This automatically downloads a small embedding model (all-MiniLM-L6-v2)
        # to turn text into numbers.
        self.vector_client = chromadb.PersistentClient(path="db/chroma_storage")
        self.vector_collection = self.vector_client.get_or_create_collection(name="meeting_transcripts")

    def _init_sql_tables(self):
        """Creates the SQL schema if it doesn't exist."""
        # Fact Table 1: The Meeting Itself
        self.sql_db.execute("""
            CREATE TABLE IF NOT EXISTS meetings (
                id VARCHAR PRIMARY KEY,
                date TIMESTAMP,
                summary TEXT,
                sentiment VARCHAR
            )
        """)
        
        # Fact Table 2: Action Items (Linked to Meeting)
        self.sql_db.execute("""
            CREATE TABLE IF NOT EXISTS action_items (
                id VARCHAR PRIMARY KEY,
                meeting_id VARCHAR,
                assignee VARCHAR,
                task TEXT,
                FOREIGN KEY (meeting_id) REFERENCES meetings(id)
            )
        """)

    def save_meeting(self, transcript_text, analysis_json):
        """
        Saves a meeting to BOTH databases.
        """
        meeting_id = str(uuid.uuid4())
        timestamp = datetime.now()
        
        print(f"💾 Saving Meeting ID: {meeting_id}...")

        # --- STEP A: Store Semantic Meaning in ChromaDB ---
        # We store the raw transcript so we can search for "concepts" later.
        self.vector_collection.add(
            documents=[transcript_text],
            metadatas=[{"date": str(timestamp), "type": "transcript"}],
            ids=[meeting_id]
        )

        # --- STEP B: Store Structured Facts in DuckDB ---
        # 1. Insert Meeting Record
        self.sql_db.execute(
            "INSERT INTO meetings VALUES (?, ?, ?, ?)",
            [meeting_id, timestamp, analysis_json['summary'], analysis_json['sentiment']]
        )

        # 2. Insert Action Items (Iterating through the list)
        for item in analysis_json['action_items']:
            action_id = str(uuid.uuid4())
            self.sql_db.execute(
                "INSERT INTO action_items VALUES (?, ?, ?, ?)",
                [action_id, meeting_id, item['owner'], item['task']]
            )
        
        print("✅ Memory Stored Successfully!")
        return meeting_id

    def query_memory(self, query_text):
        """
        Demonstrates the power of Vector Search.
        You search for 'database issues' and it finds meetings about 'latency'.
        """
        results = self.vector_collection.query(
            query_texts=[query_text],
            n_results=1
        )
        return results

# --- TEST AREA ---
if __name__ == "__main__":
    # Simulate a saved meeting
    mem = MemorySystem()
    
    # Fake Data (Simulating what the 'Brain' would output)
    fake_transcript = "We are seeing high latency in the production database."
    fake_analysis = {
        "summary": "Database latency issues discussed.",
        "sentiment": "Negative",
        "action_items": [
            {"owner": "Sarah", "task": "Fix Indexing"},
            {"owner": "Alex", "task": "Call Client"}
        ]
    }

    # 1. Save it
    mem.save_meeting(fake_transcript, fake_analysis)

    # 2. Prove we remember it (Search for a concept, not a keyword)
    print("\n🔍 Searching Memory for 'slow performance'...")
    result = mem.query_memory("slow performance")
    print(f"Found related document: {result['documents'][0]}")