import search_engine

engine = search_engine.Search_engine()

engine.set_index_loc('./search_data')

engine.index_file('1',"hello world")
engine.index_file('2', 'my name is surer')
engine.index_file('3', 'i have a big ambition')
engine.index_file('4', 'i like to learn new things')
engine.index_file('5', 'i do things to earn respect of my past self')
engine.index_file('6', 'i want to live my life to the fullest')

print(engine.search_query('self'))