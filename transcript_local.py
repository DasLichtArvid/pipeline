import whisper
import moviepy as mp

class transcript:

  def __init__(self, audio_file):
    if audio_file is None:
      self.audiofile = "platzhalter.mp3"
    else:
      self.audiofile = audio_file

  def extract_audio(self, video_file):
    clip = mp.VideoFileClip(video_file)
    clip.audio.write_audiofile(self.audiofile)

  def transcribe_audio(self, audio_file, model_size, language):
    model = whisper.load_model(model_size)
    if audio_file is None:
      audio_file = self.audiofile
    result = model.transcribe(audio_file, language=language)
    return result["text"].strip()

  def dump (self, text, filename):
    with open(filename + ".txt", "w") as text_file:
      text_file.write("%s" % text)

  def full (self, video_file):
    #extract audio from video
    self.extract_audio(video_file)

    #transcribe audio to text
    result = self.transcribe_audio(None, model_size="small", language="de")

    #dump to text
    self.dump(result, "output_test")