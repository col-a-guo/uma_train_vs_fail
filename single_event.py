#From the Global Reference doc:
#8% to get Practice Poor from failed training safe option
#Ignore Practice Poor if it's in Senior Year
#Assume 1 turn lost to Practice Poor (doc says it's often ignored which makes sense) 
#   (e.g. if you have 20 trainings left then you lose on average 0.4 trainings to it.)
#   If you do want to cure it, you lose slightly more than 1 turn on average.)


#default values:
average_stat_per_training = 40
average_stat_per_turn = 30
ev_threshold = 0.9

failure_loss = average_stat_per_turn+5+0.08*average_stat_per_turn #1 turn + 5 stats + 0.08 from practice poor

def expected_value_of_train(stat_total, failure_chance):
    return (stat_total*(1-failure_chance)-failure_loss*failure_chance)

for percent_fail in range(100):
    print("failure chance: "+str(percent_fail)+"%")
    threshold = 0
    threshold_found = False
    for stat_total in range(40, 200):
        print(str(expected_value_of_train(stat_total, percent_fail*0.01))[0:2], end=" ")
        if expected_value_of_train(stat_total, percent_fail*0.01) > 40 and threshold_found == False:
            threshold = stat_total
            threshold_found = True
    print("threshold: "+str(threshold))
    print("\n\n")