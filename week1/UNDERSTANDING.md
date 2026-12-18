           My Question
                 ↓
          Groq API (LLM)
     Understands the question
                 ↓
     Decides which tools to call
                 ↓
       ┌─────────┴─────────┐
       ↓                   ↓
get_ratios("TCS.NS")  get_ratios("INFY.NS")
       ↓                   ↓
   Yahoo Finance       Yahoo Finance
       ↓                   ↓
     18.22%              16.22%
       └─────────┬─────────┘
                 ↓
          Groq API (LLM)
     Compares and interprets data
                 ↓
       Structured JSON answer

       
- The above diagram demonstrates the information flow . I understood that pydantic helps to organise data into structured format. 
- The @tool decorator tells the llm that the function can be used by it. 
- We are fetching the data (i.e. prices from yfinance and using Groq for intelligence , that is, it understands our question, calls the appropriate function to address the solution and returns the response in a well structured manner as dictated in agents.py)

- The whole purpose of this project is agent orchestration, many agents working collaboratively in their particular specialization and generating the optimal response.
