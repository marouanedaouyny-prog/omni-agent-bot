"""Suggest and generate new agents based on task history."""
import sqlite3
import logging
from core.agent_factory import AgentFactory
from agents.base import BaseAgent

logger = logging.getLogger(__name__)

class AgentSuggester:
    """Analyzes task history and suggests/generates agents for repeated tasks."""
    def __init__(self, db_path='omniagent.db'):
        self.db_path = db_path

    def get_frequent_tasks(self, min_count=3):
        """Return descriptions of tasks that appear at least min_count times."""
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''SELECT description, COUNT(*) as cnt FROM tasks GROUP BY description HAVING cnt >= ?''', (min_count,))
        results = c.fetchall()
        conn.close()
        return [desc for desc, cnt in results]

    def generate_agent_class(self, task_description):
        """Dynamically generate a new agent class for a specific task."""
        class_name = f"CustomAgent_{abs(hash(task_description)) % 10000}"
        def execute(self, task):
            return f"Executing learned task: {task_description} with input: {task}"
        agent_class = type(class_name, (BaseAgent,), {"execute": execute})
        AgentFactory.register(class_name.lower(), agent_class)
        logger.info(f"✓ Generated and registered agent: {class_name}")
        return agent_class

    def suggest_and_generate_agents(self):
        """Suggest and generate agents for frequent tasks."""
        frequent_tasks = self.get_frequent_tasks()
        for desc in frequent_tasks:
            self.generate_agent_class(desc)
        return frequent_tasks

# Usage example (call at startup or periodically):
# suggester = AgentSuggester()
# suggester.suggest_and_generate_agents()
