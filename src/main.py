import streamlit as st
import time
from sparql_handler import process_question_and_get_sparql_data 
from logger import setup_logger 
from streamlit_option_menu import option_menu

# #progress bar of app
# txt = "% Completed"
# progress_bar = st.progress(0, text = txt)
# for pr in range (100) :
#     time.sleep(0.1)
#     progress_bar.progress(pr + 1 , text = txt)


# # Check if 'has_run' is not set in session_state, and if not, set it to False
# if 'has_run' not in st.session_state:
#     st.session_state.has_run = False

# # Initialize the progress bar and run the loop only if it hasn't been run before
# if not st.session_state.has_run:
#     progress_bar_container = st.empty()
#     # Initialize the progress bar
#     txt = "% Completed"
#     progress_bar = st.progress(0, text=txt)
    
#     # Run the loop to update the progress bar
#     for pr in range(100):
#         time.sleep(0.1)  # Simulate some work being done
#         progress_bar.progress(pr + 1, text=txt)  # Update progress bar
    
#     # Set the flag to True so that the loop won't run again on next page load
#     st.session_state.has_run = True
#     progress_bar_container.empty()
#-----------------------------------------------------------------------------------------------------------------
logger=setup_logger()

header = st.container()

def streamlit_ui():
    with st.sidebar:
        # choice = option_menu( 'KG-QA', ['Home', 'Our Team'])  
        choice = option_menu( menu_title= 'KG-QA',
                             options = ['Home', 'Our Team'],
                             icons = ['house','envelope'],
                             menu_icon = "cast",
                             default_index=0,)  


    if choice == 'Home':
        with header:
            st.title( 'LLM KG Chat with me')
            # Initialize chat history
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Message will look like
        # {
        #     "messages": [
        #         {"role": "user", "content": "Your prompt"},
        #         {"role": "assistant", "content": "Chatbot Response "}
        #     ]
        # }

        # Display chat messages from history on app rerun
        for message in st.session_state.messages: 
            with st.chat_message(message["role"]):
                st.markdown(message["content"])


        if prompt := st.chat_input("What is up?"):  #this line will check if the prompt is empty or not
            # Display user message in chat message container
            with st.chat_message("user"):
                st.markdown(prompt)
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})

            # Start the timer to measure response time
            start_time = time.time()

            # Create a placeholder for dynamically updating the time taken
            time_placeholder = st.sidebar.empty()

            # Display assistant response in chat message container
            with st.chat_message("assistant"):
                message_placeholder = st.empty()
                full_response = ""
                with st.spinner('Fetching the answer...'):
                    response = process_question_and_get_sparql_data(prompt)   

            # Calculate the time taken for the response
            end_time = time.time()
            time_taken = end_time - start_time  # Time in seconds

            # Display assistant response with the time taken for the request
            message_placeholder.markdown(response)

            # Update time dynamically in the placeholder
            time_placeholder.markdown(f"**Time Taken for Response**: {time_taken:.2f} seconds")
            st.session_state.messages.append({"role": "assistant", "content": response})
        
      
    elif choice == 'Our Team': 
        st.title("Leuphana university")

streamlit_ui()