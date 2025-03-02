from langchain.prompts import FewShotPromptTemplate, PromptTemplate

Entity_Relation_examples = [
    {
        "Question": "What is the capital of Japan?",
        "Response": '{{"Entity": "Japan", "Relationship": "capital", "Meaning": "Retrieve the capital city of Japan"}}'
    },
    {
        "Question": "Who founded Tesla Motors?",
        "Response": '{{"Entity": "Tesla Motors", "Relationship": "founder", "Meaning": "Identify the person who founded Tesla Motors"}}'
    },
    {
        "Question": "What is the population of New York City?",
        "Response": '{{"Entity": "New York City", "Relationship": "population", "Meaning": "Get the total population of New York City"}}'
    },
    {
        "Question": "Who is the author of The Great Gatsby?",
        "Response": '{{"Entity": "The Great Gatsby", "Relationship": "author", "Meaning": "Find the author of the book The Great Gatsby"}}'
    },
    {
        "Question": "When was the Eiffel Tower constructed?",
        "Response": '{{"Entity": "Eiffel Tower", "Relationship": "constructionDate", "Meaning": "Retrieve the year the Eiffel Tower was constructed"}}'
    },
    {
        "Question": "What is the area of Australia?",
        "Response": '{{"Entity": "Australia", "Relationship": "area", "Meaning": "Get the total area of Australia"}}'
    },
    {
        "Question": "Who composed the music for Star Wars?",
        "Response": '{{"Entity": "Star Wars", "Relationship": "composer", "Meaning": "Identify the composer of the music for Star Wars"}}'
    },
    {
        "Question": "What is the tallest building in the world?",
        "Response": '{{"Entity": "world", "Relationship": "tallest building", "Meaning": "Find the tallest building in the world"}}'
    },
    {
        "Question": "Which river flows through Cairo?",
        "Response": '{{"Entity": "Cairo", "Relationship": "river", "Meaning": "Identify the river that flows through Cairo"}}'
    },
    {
        "Question": "What is the official language of Argentina?",
        "Response": '{{"Entity": "Argentina", "Relationship": "officialLanguage", "Meaning": "Get the official language spoken in Argentina"}}'
    }
]

Entity_Relation_examples1 =[
  {
  "Question": "Who directed the movie Inception?",
  "Response": '{{"Entity": "Inception","Relationship": "director", "Meaning": "The question is asking for the person who directed the movie Inception."}}'
},
{
  "Question": "Who are the actors in the movie Interstellar?",
  "Response": '{{"Entity": "Interstellar","Relationship": "actors", "Meaning": "The question is asking for the individuals who acted in the movie Interstellar."}}'
},
{
  "Question": "What is the release year of the movie The Dark Knight?",
  "Response": '{{"Entity": "The Dark Knight","Relationship": "release year", "Meaning": "The question is asking for the year in which the movie The Dark Knight was released."}}'
},
{
  "Question": "What awards has the movie Inception won?",
  "Response": '{{"Entity": "Inception","Relationship": "awards", "Meaning": "The question is asking for the awards that the movie Inception has won."}}'
}
]

# Define the prompt template for Entity & Relation individual examples
Entity_Relation_example_prompt = PromptTemplate.from_template(
    "Question: {Question}\nResponse: {Response}"
)
 

# # Few-shot prompt template for Entity & Relation
# Entity_Relation_prompt = FewShotPromptTemplate(
#     examples=Entity_Relation_examples[:],  # Using the first 3 examples
#     example_prompt=Entity_Relation_example_prompt,
#     # prefix="You are an expert in information extraction. Given an input question, identify the main entity and its Relationship.\n\nBelow is the input question:\n{Question}\n\nProvide the response in the following format:\n{{\"Entity\": \"<Entity Name>\", \"Relationship\": \"<Relationship>\",}}",
#     input_variables=["Question"],  # Ensure the variable name is correct
# )

Entity_Relation_prompt = FewShotPromptTemplate(
    examples=Entity_Relation_examples[:],  # Using the first 3 examples
    example_prompt=Entity_Relation_example_prompt,
    prefix="""
    Extract the entity and relationship from the provided question and generate the meaning of the question that will be used to create a SPARQL query.\n\nInput:\nQuestion: '{Question}'\n\nInstructions:\nExtract the Entity: Identify the main entity or subject mentioned in the question.\n\nExtract the Relationship: Identify the relationship or attribute being inquired about in the question.\nMeaning: Provide a brief explanation of the question's meaning and how it translates to a SPARQL query.\nProvide the response in the following format:\n{{\"Entity\": \"<Entity Name>\", \"Relationship\": \"<Relationship>\",\"Meaning\": \"<Meaning>\"\n
    Here are some examples 
    """,
    suffix="Question: {Question},\nResponse:",
    input_variables=["Question"],  # Ensure the variable name is correct
)

#Testing
# print(Entity_Relation_prompt.format(Question="What is the area of India?"))


#For generating SPARQL query using entities and relationships extracted above
Sparql_Query_examples1 = [
    {
        "Entity": "Albert Einstein", 
        "Relationship": "birthplace", 
        "Query": "PREFIX dbo: <http://dbpedia.org/ontology/> PREFIX dbr: <http://dbpedia.org/resource/> SELECT ?birthplace WHERE {{ dbr:Albert_Einstein dbo:birthPlace ?birthplace . }}", 
        "Meaning": "birthplace"
    },
    {
        "Entity": "Barack Obama", 
        "Relationship": "birthdate", 
        "Query": "PREFIX dbo: <http://dbpedia.org/ontology/> PREFIX dbr: <http://dbpedia.org/resource/> SELECT ?birthdate WHERE {{ dbr:Barack_Obama dbo:birthDate ?birthdate . }}", 
        "Meaning": "birthdate"
    },
    {
        "Entity": "Leonardo da Vinci", 
        "Relationship": "works", 
        "Query": "PREFIX dbo: <http://dbpedia.org/ontology/> PREFIX dbr: <http://dbpedia.org/resource/> SELECT ?work WHERE {{ dbr:Leonardo_da_Vinci dbo:works ?work . }}", 
        "Meaning": "works"
    },
    {
        "Entity": "United States", 
        "Relationship": "area", 
        "Query": "PREFIX dbo: <http://dbpedia.org/ontology/> PREFIX dbr: <http://dbpedia.org/resource/> SELECT ?area WHERE {{ dbr:United_States dbo:areaTotal ?area . }}", 
        "Meaning": "area"
    },
    {
        "Entity": "Shakespeare", 
        "Relationship": "plays", 
        "Query": "PREFIX dbo: <http://dbpedia.org/ontology/> PREFIX dbr: <http://dbpedia.org/resource/> SELECT ?play WHERE {{ dbr:William_Shakespeare dbo:play ?play . }}", 
        "Meaning": "plays"
    }
]

Sparql_Query_examples = []

Sparql_Query_example_prompt = PromptTemplate.from_template(
    "Entity: {Entity}\nRelationship:{Relationship}\nMeaning: {Meaning},\nSPARQL Query:{Query} "
)


Sparql_Query_prompt = FewShotPromptTemplate(
    examples=Sparql_Query_examples[:],  # Using the first 3 examples
    example_prompt=Sparql_Query_example_prompt,
    prefix="""You are an expert in generating SPARQL queries using DBpedia knowledge graph. Given an entity ,its relationship and meaning of the question, generate a valid SPARQL query to retrieve relevant information from DBpedia. 
    Include the necessary PREFIX declarations:

PREFIX dbo: <http://dbpedia.org/ontology/>       
PREFIX dbr: <http://dbpedia.org/resource/>        

xsd: <http://www.w3.org/2001/XMLSchema#> etc

Return only the SPARQL query without any additional explanations.
Ensure that the interpretation of the question aligns with the output of the query, even if the entities and relationships seem illogical or nonsensical.
Below is the entity,relationship, Query examples:
.""",
    suffix="Entity: {Entity}\nRelationship:{Relationship}\nMeaning:{Meaning},\nSPARQL Query:",
    input_variables=["Entity", "Relationship","Meaning"],
)


#Testing
# print(Sparql_Query_prompt.format(Entity= "Canada", Relationship= "area",Meaning="LOCATION"))