# LangChain
from langchain_groq import ChatGroq
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableParallel,RunnablePassthrough,RunnableLambda
from langchain_core.output_parsers import StrOutputParser

# YouTube Transcript
from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled

# FAISS
from langchain_community.vectorstores import FAISS

# Embeddings
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

def get_ans(video_id,question):
    load_dotenv()
    llm = ChatGroq( model="openai/gpt-oss-20b", temperature=0.2 )

    #indexing and extract transcripts
    video_id = "fDsx3L67pD8"
    try:
        transcript_list = YouTubeTranscriptApi().fetch(video_id,    languages=['bn'])
        #join the flatten text
        transcript = " ".join(chunk.text for chunk in transcript_list)
    #print(transcript)
    except TranscriptsDisabled:
        print('no bangla transcritps')

    #text spliting

    splitter = RecursiveCharacterTextSplitter(chunk_size = 2000, chunk_overlap = 200)
    docs = splitter.create_documents([transcript])

    #embedding
    embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    vectorstore = FAISS.from_documents(documents=docs, embedding=embedding)


    #Retriever

    retriever = vectorstore.as_retriever(search_type='similarity', search_kwargs={'k': 3})



    #prompt

    prompt = PromptTemplate(
    template="""
        you are a helpful assistant,
        answer only from the provided transcripts,
        if not found ans just say i dont know
        {context}
        question : {question}
    """,
    input_variables= ['context','question']
    )



    #Building Chain


    def format_doc(retriver_doc):
        context_text = "\n\n".join(doc.page_content for doc in    retriver_doc)
        return context_text

    parallel_chain = RunnableParallel({
    'context': retriever|RunnableLambda(format_doc),
    'question':RunnablePassthrough()
    })


    parser = StrOutputParser()

    main_chain = parallel_chain|prompt|llm|parser

    res=main_chain.invoke("ভিডিওটির সারাংশ ৫টি বাক্যে বলো")
    return res
