import json
import re

class config_Error (Exception) :
    pass

class Parsing:
    def __init__(self , file):
        self.config_file = file
        
    def parse_config(self) -> dict | None:

        default_config = {
            "highscore_filename": "highscores.json",
            "lives": 3,
            "pacgum": 42,
            "points_per_pacgum": 10,
            "points_per_super_pacgum": 50,
            "points_per_ghost": 200,
            "seed": 42,
            "level_max_time": 90,
            "level": [
                { "width": 15, "height": 15 },
                { "width": 15, "height": 15 },
                { "width": 16, "height": 16 },
                { "width": 17, "height": 17 },
                { "width": 18, "height": 18 },
                { "width": 19, "height": 19 },
                { "width": 20, "height": 20 },
                { "width": 21, "height": 21 },
                { "width": 22, "height": 22 },
                { "width": 23, "height": 23 }
            ]
        }
        
        default_structure = [
            '{\n',
            '    "highscore_filename": str,\n',
            '    "lives": int,\n',
            '    "pacgum": int,\n',
            '    "points_per_pacgum": int,\n',
            '    "points_per_super_pacgum": int,\n',
            '    "points_per_ghost": int,\n',
            '    "seed": int,\n',
            '    "level_max_time": int,\n',
            '    "level": [\n',
            '        # At least 10 levels are required\n',
            '        { "width": int, "height": int }\n',
            '    ]\n',
            '}\n'
        ]

        try :

            with open(self.config_file , mode='r' ) as f:

                content = f.readlines()

                lines = [
                    line for line in content if  not line.strip().startswith(("#" , "//"))
                ]
                lines = "".join(lines)

                # Replace missing JSON values with null
                # I use here regex expressions that help me with the functionality of substitute inside the re module
                # so the re.sub take on its args a pattern as str and a replacement as str or pattern and the string it should be str
                # first I use capturing groups that we assign to them with parenthesis () so each part I wrap it into a captured group
                # I was used to use the positive lookahead but I skip them
                # aboute regex expressions : \" to avoid interpreting of quotation , | is or 
                # for the capturing groups I targeted them with \\i in a match object we target them with .group(i)
                
                lines = re.sub(
                    "(\"[a-zA-Z0-9_]+\"\s*:)(\s*)(,|})",
                    "\\1null\\3",
                    lines
                    )
                
                
                config: dict = json.loads(lines)
                if not isinstance(config , dict):
                    raise config_Error(f"This is the structure that you should follow :\n {''.join(default_structure)}")

                
                list_errors : list = [] # list of str errors
                list_logs : list = []
                MISSING = "KEY_NOT_FOUND"
                
                # highscore file parsing
                highscore_filename : str = config.get("highscore_filename" , MISSING)
                if (highscore_filename == MISSING) :
                    list_errors.append(("highscore file name < \"highscore_filename\" : > key is not provided"))
                elif not isinstance(highscore_filename , str) :
                    if highscore_filename is None :
                        config["highscore_filename"] = default_config["highscore_filename"]
                        list_logs.append(f"Missing highscore_filename value - switching to default")
                    else :
                        config["highscore_filename"] = default_config["highscore_filename"]
                        list_logs.append(f"type of highscore filename value <{highscore_filename}> is not a string switching to the default")
                # elif (not highscore_filename.strip().endswith(".json")) :
                #     config["highscore_filename"] = default_config["highscore_filename"]
                #     list_logs.append(f"{highscore_filename} is not accepted should end with <.json> switching to the default")
                
                elif (highscore_filename.lower().strip() == "config.json"):
                    config["highscore_filename"] = default_config["highscore_filename"]
                    list_logs.append(f"{highscore_filename} is not accepted : <config.json> switching to the default")
                
                elif (highscore_filename.strip() != highscore_filename):
                    config["highscore_filename"] = highscore_filename.strip()
                  
                # lives property parsing
                lives = config.get("lives" , MISSING)
                if (lives == MISSING):
                    list_errors.append(("The lives key < \"lives\" : > is missing"))
                elif  not isinstance(lives , int) or isinstance(lives , bool):
                    if lives is None :
                        config["lives"] = default_config["lives"]
                        list_logs.append(f"Missing lives value - switching to default")
                    else :
                        config["lives"] = default_config["lives"]
                        list_logs.append(f"type of lives value : {type(lives)} switching to the default")
                elif not ( lives > 0 and lives <= 10) :
                    config["lives"] = default_config["lives"]
                    list_logs.append(f"The lives value should be in this range  | 0 < lives <= 10 | lives val : {lives} - switching to default")
                    
                
                # pacgum property parsing
                pacgum = config.get("pacgum" , MISSING)
                if pacgum == MISSING :
                    list_errors.append(("missing key of pacgum <\"pacgum\":>"))
                elif not isinstance(pacgum , int) or isinstance(pacgum , bool):
                    if pacgum is None :
                        config["pacgum"] = default_config["pacgum"]
                        list_logs.append(f"Missing pacgum value - switching to default")
                    else :
                        config["pacgum"] = default_config["pacgum"]
                        list_logs.append(f"type of pacgum value : {type(pacgum)} switching to the default")
                # elif not (pacgum > 0 and pacgum <= 117) :
                #     config["pacgum"] = default_config["pacgum"]
                #     list_logs.append(f"The pacgum value should be in this range  | 0 < pacgum <= 42 | lives val : {pacgum} - switching to default")

                # points per pacgum property parsing
                points_per_pacgum = config.get("points_per_pacgum" , MISSING)
                if points_per_pacgum == MISSING:
                    list_errors.append(("missing key points_per_pacgum <\"points_per_pacgum\">"))
                elif not isinstance(points_per_pacgum , int) or isinstance(points_per_pacgum , bool):
                    if points_per_pacgum is None :
                        config["points_per_pacgum"] = default_config["points_per_pacgum"]
                        list_logs.append(f"Missing points_per_pacgum value - switching to default")
                    else :
                        config["points_per_pacgum"] = default_config["points_per_pacgum"]
                        list_logs.append(f"type of points_per_pacgum value : {type(points_per_pacgum)} switching to the default")
                elif not (points_per_pacgum > 0 and points_per_pacgum <= 25) :
                    config["points_per_pacgum"] = default_config["points_per_pacgum"]
                    list_logs.append(f"The points_per_pacgum value should be in this range  | 0 < points_per_pacgum <= 25 | points_per_pacgum val : {points_per_pacgum} - switching to default")

                # points per super pacgum property parsing
                points_per_super_pacgum = config.get("points_per_super_pacgum" , MISSING)
                if points_per_super_pacgum == MISSING :
                    list_errors.append(("missing key <\"points_per_super_pacgum\":>"))
                elif not isinstance(points_per_super_pacgum , int) or isinstance(points_per_super_pacgum , bool):
                    if points_per_super_pacgum is None :
                        config["points_per_super_pacgum"] = default_config["points_per_super_pacgum"]
                        list_logs.append(f"Missing points_per_super_pacgum value - switching to default")
                    else :
                        config["points_per_super_pacgum"] = default_config["points_per_super_pacgum"]
                        list_logs.append(f"type of points_per_super_pacgum value : {type(points_per_super_pacgum)} switching to the default")
                elif not (points_per_super_pacgum >= 50 and points_per_super_pacgum <= 75) :
                    config["points_per_super_pacgum"] = default_config["points_per_super_pacgum"]
                    list_logs.append(f"The points_per_super_pacgum value should be in this range  | 50 <= points_per_super_pacgum <= 75 | points_per_super_pacgum val : {points_per_super_pacgum} - switching to default")
                    
                

                # points per ghost property  parsing
                points_per_ghost = config.get("points_per_ghost" , MISSING)
                if points_per_ghost == MISSING :
                    list_errors.append(("missing key <\"points_per_ghost\":>"))
                elif not isinstance(points_per_ghost , int) or isinstance(points_per_ghost , bool):
                    if points_per_ghost is None :
                        config["points_per_ghost"] = default_config["points_per_ghost"]
                        list_logs.append(f"Missing points_per_ghost value - switching to default")
                    else :
                        config["points_per_ghost"] = default_config["points_per_ghost"]
                        list_logs.append(f"type of points_per_ghost value : {type(points_per_ghost)} switching to the default")
                elif not (points_per_ghost >= 200 and points_per_ghost <= 250) :
                    config["points_per_ghost"] = default_config["points_per_ghost"]
                    list_logs.append(f"The points_per_ghost value should be in this range  | 200 <= points_per_ghost <= 250 | points_per_ghost val : {points_per_ghost} - switching to default ")

                # seed property parsing
                seed = config.get("seed" , MISSING)
                if seed == MISSING :
                    list_errors.append(("Missing key <\"seed\":>"))
                elif not isinstance(seed , int) or isinstance(seed , bool):
                    if seed is None :
                        config["seed"] = default_config["seed"]
                        list_logs.append(f"Missing seed value - switching to default")
                    else :
                        config["seed"] = default_config["seed"]
                        list_logs.append(f"type of seed value : {type(seed)} switching to the default")
                elif seed != 42 :
                    config["seed"] = default_config["seed"]
                    list_logs.append(f"The seed value should be exactly '42' - seed val : {seed} - switching to default")

                # level max time property parsing
                level_max_time = config.get("level_max_time" , MISSING)
                if level_max_time == MISSING:
                    list_errors.append(("missing key <\"level_max_time\":>"))
                elif not isinstance(level_max_time , int) or isinstance(level_max_time , bool):
                    if level_max_time is None :
                        config["level_max_time"] = default_config["level_max_time"]
                        list_logs.append(f"Missing level_max_time value - switching to default")
                    else :
                        config["level_max_time"] = default_config["level_max_time"]
                        list_logs.append(f"type of level_max_time value : {type(level_max_time)} switching to the default")
                # elif not (level_max_time >= 90 and level_max_time <= 120) :
                #     config["level_max_time"] = default_config["level_max_time"]
                #     list_logs.append(f"The level_max_time value should be in this range  | 90 <= level_max_time <= 120 | level_max_time val : {level_max_time} - switching to default")

                # level array parsing
                level = config.get("level" , MISSING)
                if level == MISSING :
                    list_errors.append("level key is missing <\"level\":>")
                    raise(config_Error("\n".join(list_errors)))
                elif level is None :
                    config["level"] = default_config["level"]
                    list_logs.append(f"levels array val is missing - switching to default")
                    level = config.get("level")

                elif not isinstance(level , list):
                    config["level"] = default_config["level"]
                    level = config["level"]
                    list_logs.append("level value should be a list of dictionaries - switching to default")
                    
                if list_errors :
                    raise config_Error("\n".join(list_errors))
                
                elif len(level) < 10 :
                    list_logs.append(f"The levels should be at least 10 levels got {len(level)} - switching to defaults")
                    i = len(level)
                    while (i < 10):
                        level.append(default_config["level"][i])
                        i+=1
                        

                flag = 0
                for level_index , level_dict in enumerate(level , 1) :
                    if not isinstance(level_dict , dict):
                        list_errors.append(f"the level {level_index} is not a dict")
                        flag = 1
                if flag == 1 :
                    raise(config_Error("\n".join(list_errors))) 
                
                for level_index , level_dict in enumerate (level , 1) :
                    
                    width = level_dict.get("width" , MISSING)
                    if width == MISSING:
                        list_errors.append(f"missing key width of the level_{level_index} ")
                    elif not isinstance(width , int) or isinstance(width , bool):
                        config["level"][level_index - 1]["width"] = default_config["level"][level_index - 1]["width"]
                        list_logs.append(f"The width value of the level {level_index} is type : {type(width)} - switching to default")
                    
                    height = level_dict.get("height" , MISSING)
                    if height == MISSING :
                        list_errors.append(f"missing key height of the level_{level_index}")
                    elif not isinstance(height , int) or isinstance(height , bool):
                        config["level"][level_index - 1]["height"] = default_config["level"][level_index - 1]["height"]
                        list_logs.append(f"The height value of the level {level_index} is type : {type(height)} - switching to default")                    

                if list_errors :
                    raise config_Error("\n".join(list_errors))

                # ignore the invalid keys 
                valid_keys = ["highscore_filename" , "lives" , "pacgum" ,
                                "points_per_pacgum" , "points_per_super_pacgum",
                                "points_per_ghost", "seed" , 
                                "level_max_time" , "level",
                                ]
                valid_level_keys = ["width" , "height"]
                
                for key in list(config.keys()):
                    if not key in valid_keys :
                        del config[key]
                    if key == "level" :
                        for item_idx , item in enumerate( config["level"] ) :
                            for key in list(item.keys()) :
                                if not key in valid_level_keys :
                                    del config["level"][item_idx][key]
                        
                if list_logs :
                    print("\n".join(list_logs))
                
                return config
                    
        except FileNotFoundError as e:
            raise config_Error(f"Missing File of config <{e.filename}>")

        except json.JSONDecodeError as e:
            raise config_Error(f"{str(e)} in {self.config_file}")
            

        except config_Error as e:
            raise(config_Error(str(e)))
