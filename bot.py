import os, asyncio
from pipecat.services.google import GoogleLLMService
from pipecat.transports.services.daily import DailyTransport
from pipecat.pipeline.pipeline import Pipeline
from dotenv import load_dotenv

load_dotenv()

async def start_interpreter():
    # 初始化传输层
    transport = DailyTransport(
        api_key=os.getenv("DAILY_API_KEY"),
        bot_name="Interpreter"
    )
    
    # 配置 Gemini Flash：关键在于 System Instruction
    llm = GoogleLLMService(
        api_key=os.getenv("GOOGLE_API_KEY"),
        model="gemini-2.5-flash",
        system_instruction="你是一个实时同声传译员。不要闲聊！我说中文你翻英文，我说英文你翻中文。采用流式输出，一旦理解语义立即翻译，不要等我停顿。"
    )

    # 组装流水线
    pipeline = Pipeline([transport.input(), llm, transport.output()])
    await pipeline.run()

if __name__ == "__main__":
    asyncio.run(start_interpreter())
