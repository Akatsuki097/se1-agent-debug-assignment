import sys
import logging
from agent.agent import answer

# Configure logging with more detailed format
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# Set specific log levels for different modules if needed
# logging.getLogger('agent.llm').setLevel(logging.DEBUG)
# logging.getLogger('agent.tools').setLevel(logging.DEBUG)
# logging.getLogger('agent.agent').setLevel(logging.DEBUG)

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py \"your question here\"")
        sys.exit(1)
    
    q = " ".join(sys.argv[1:])
    logger = logging.getLogger(__name__)
    logger.info(f"Processing query: {q}")
    
    out = answer(q)
    print(out)

if __name__ == "__main__":
    main()