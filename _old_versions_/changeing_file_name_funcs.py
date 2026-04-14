import os
import shutil


def rename_lowercase(path_folder, file_list):
    """Renomeia todos os arquivos na lista com para lowercase
    
    Exemplo de uso:
    ----------------
    >>> p = "C:\\dados_\\empreender\\kdp_audible\\tools\\kdspy\\data\\2021-04-23"
    >>> f_list = os.listdir(p)
    >>> rename_lowercase(p, f_list)

    """
    for file in file_list:
        orig_file_path = os.path.join(path_folder, file)
        beg = file.split('_')[0]
        mid = file.split('_')[1].swapcase()
        end = file.split('_')[2].swapcase()
        new_name = beg + "_" + mid + "_"+ end
        new_file_path = os.path.join(path_folder, new_name)
        os.rename(orig_file_path,new_file_path)
    return


def _change_file_names2(path_folder, file_list):
    """usado para corrigir os nomes dos primeiros batches    

    path_data     = os.path.abspath(".\\data\\")
    folders       = os.listdir(path_data)
    path_folders  = [os.path.join(path_data, folder) for folder in folders]
    actual_folder = path_folders[2]
    all_files     = os.listdir(actual_folder)
    csv_files     = list(filter(lambda f: f.endswith('.csv'), all_files))
    
    """
    for f in file_list:
        src = os.path.join(path_folder, f)
        beg_str = f.split('_')[0]
        mid_str = f.split('_')[1]
        end_str = f.split('_')[-1]
        d={'bad':'-1#', 'medium':'0#','good':'1#'}
        last_str = ''.join([d[w] if w in d.keys() else w+'#' for w in end_str.split('#')])\
                     .replace('.csv#','.csv')
        new_str = beg_str +"_"+ mid_str+"_"+ last_str
        #
        changed = os.path.join(path_folder, new_str)

        os.rename(src, changed)
        #print(src)
        #print(changed)
        
        
def change_file_names(path_folder, file_list):
    """usado para corrigir os nomes do primeiro batch

    Path_data    = os.path.abspath(".\\data\\")
    folders      = os.listdir(path_data)
    path_folders = [os.path.join(path_data, folder) for folder in folders]
    all_files    = os.listdir(path_folders[0]) # índice da pasta
    csv_files    = list(filter(lambda f: f.endswith('.csv'), all_files))   

    """
    for f in file_list:
        src = os.path.join(path_folder, f)    

        beg_str = '-'.join(f.split('_')[:-2])
        mid_str = ''.join(f.split('_')[3])
        end_str = f.split('_')[-1].replace("&","#")
        new_str = beg_str +"_"+ mid_str+"_"+ end_str

        changed = os.path.join(path_folder, new_str)

        os.rename(src, changed)
        #print(src)
        #print(changed)