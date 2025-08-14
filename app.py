import streamlit as st
import pandas as pd
from openai import OpenAI
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Language options
LANGUAGES = {
    "English": "영어",
    "Korean": "한국어",
    "Japanese": "일본어",
    "Chinese": "중국어",
    "Spanish": "스페인어",
    "French": "프랑스어",
    "German": "독일어",
    "Russian": "러시아어"
}

def translate_text(text, context_list=None, speaker=None, topic=None, source_lang=None, target_lang=None):
    """Translate text using OpenAI API with context consideration"""
    try:
        # Skip empty text
        if pd.isna(text) or str(text).strip() == "":
            return ""
            
        messages = [
            {"role": "system", "content": f"You are a professional translator. Translate the following text from {source_lang} to {target_lang}. Always use formal speech (존댓말) in the translation. Keep the original meaning and tone. If the text is part of a conversation, maintain the conversational style and context. Pay special attention to the speaker's identity and their speaking style. Return only the translated text without any additional formatting or speaker information."}
        ]
        
        # Add topic information if provided
        if topic:
            messages.append({"role": "system", "content": f"Topic of the conversation: {topic}"})
        
        if context_list and len(context_list) > 0:
            context = "\n".join([f"Previous translation {i+1}: {ctx}" for i, ctx in enumerate(context_list)])
            messages.append({"role": "system", "content": f"Previous context:\n{context}"})
        
        if speaker:
            messages.append({"role": "system", "content": f"Current speaker: {speaker}"})
        
        messages.append({"role": "user", "content": text})
        
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )
        return response.choices[0].message.content
    except Exception as e:
        st.error(f"Translation error: {str(e)}")
        return text

def get_translated_filename(original_filename):
    """Generate translated filename from original filename"""
    name, ext = os.path.splitext(original_filename)
    return f"{name} (translated){ext}"

def main():
    st.title("Interview Transcript Translator")
    st.write("Upload your CSV file and translate the selected columns")

    # File upload
    uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
    
    if uploaded_file is not None:
        try:
            # Read CSV file
            df = pd.read_csv(uploaded_file)
            
            # Check if dataframe is empty
            if df.empty:
                st.warning("The uploaded file is empty.")
                return
                
            # Add translation settings
            st.write("### Translation Settings")
            
            # Language selection
            col1, col2 = st.columns(2)
            with col1:
                source_lang = st.selectbox(
                    "Source Language",
                    options=list(LANGUAGES.keys()),
                    index=0  # Default to English
                )
            with col2:
                target_lang = st.selectbox(
                    "Target Language",
                    options=list(LANGUAGES.keys()),
                    index=1  # Default to Korean
                )
            
            # Topic input
            topic = st.text_input(
                "Topic of the conversation", 
                value="Organizational Memory Management Practices in a University Lab",
                help="Enter the main topic or subject of the conversation to improve translation accuracy"
            )
            
            # Display column selection
            st.write("### Select Columns to Translate")
            selected_columns = st.multiselect(
                "Columns",
                options=df.columns.tolist(),
                default=["Transcript"] if "Transcript" in df.columns else None
            )
            
            # Check if Speaker column exists
            has_speaker = "Speaker" in df.columns
            
            if selected_columns:
                if st.button("Translate"):
                    # Create a copy of the dataframe
                    translated_df = df.copy()
                    
                    # Create progress bar and status text
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    # Create a container for showing translation progress
                    translation_container = st.container()
                    with translation_container:
                        st.write("Translation Progress:")
                        translated_text = st.empty()
                    
                    total_items = len(selected_columns) * len(df)
                    completed_items = 0
                    
                    # Context window size (number of previous translations to consider)
                    CONTEXT_WINDOW = 3
                    
                    # Store translations temporarily
                    translations_dict = {}
                    
                    # Translate selected columns
                    for col_idx, col in enumerate(selected_columns):
                        status_text.text(f"Translating column: {col}")
                        
                        # Create a new column name for translated content
                        translated_col_name = f"{col} (translated)"
                        
                        # Create a temporary list to store translations
                        translations = []
                        context_list = []
                        
                        # Translate each row
                        for row_idx, text in enumerate(df[col]):
                            # Update status
                            status_text.text(f"Translating column '{col}' - Row {row_idx + 1}/{len(df)}")
                            
                            # Get speaker information if available
                            speaker = df["Speaker"].iloc[row_idx] if has_speaker else None
                            
                            # Translate text with context and speaker information
                            translated_text_result = translate_text(
                                text, 
                                context_list, 
                                speaker,
                                topic,
                                LANGUAGES[source_lang],
                                LANGUAGES[target_lang]
                            )
                            translations.append(translated_text_result)
                            
                            # Update context list with speaker information
                            if translated_text_result:  # Only add non-empty translations to context
                                context_entry = f"{speaker}: {translated_text_result}" if speaker else translated_text_result
                                context_list.append(context_entry)
                                if len(context_list) > CONTEXT_WINDOW:
                                    context_list.pop(0)  # Remove the oldest translation
                            
                            # Show translated text
                            if translated_text_result:  # Only show non-empty translations
                                translated_text.text(translated_text_result)
                            
                            # Update progress
                            completed_items += 1
                            progress = completed_items / total_items
                            progress_bar.progress(progress)
                        
                        # Store translations for later insertion
                        translations_dict[col] = translations
                    
                    status_text.text("Translation completed!")
                    
                    # Reorder columns to insert translations right after their original columns
                    new_columns = []
                    for col in df.columns:
                        new_columns.append(col)
                        if col in selected_columns:
                            translated_col_name = f"{col} (translated)"
                            translated_df[translated_col_name] = translations_dict[col]
                            new_columns.append(translated_col_name)
                    
                    # Reorder the dataframe columns
                    translated_df = translated_df[new_columns]
                    
                    # Display the translated dataframe
                    st.write("Translated Data:")
                    st.dataframe(translated_df)
                    
                    # Generate translated filename
                    translated_filename = get_translated_filename(uploaded_file.name)
                    
                    # Download button for translated CSV with proper encoding
                    csv = translated_df.to_csv(index=False, encoding='utf-8-sig')
                    st.download_button(
                        label="Download translated CSV",
                        data=csv,
                        file_name=translated_filename,
                        mime="text/csv"
                    )
        except Exception as e:
            st.error(f"Error processing the file: {str(e)}")

if __name__ == "__main__":
    main() 