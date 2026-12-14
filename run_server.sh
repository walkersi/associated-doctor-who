cd code
python3 -m datasets.story_preprocessor
sudo python3 -m flask --app "server/webserver" run --host=0.0.0.0 -p 80