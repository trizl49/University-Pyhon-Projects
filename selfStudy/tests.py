# def check(actual, expected, description):
#     if actual == expected:
#         print("PASS:", description)
#     else:
#         print("FAIL:", description, "| expected", expected, "but got", actual)
 
 
# def test_readiness_message_boundaries():
#     # normal case
#     check(readiness_message(0), "Festival line-up is confirmed.", "0 unconfirmed minutes")
#     check(readiness_message(60), "Almost ready.", "60 minutes is still 'Almost ready' (boundary)")
#     check(readiness_message(61), "Several acts still need confirmation.", "61 minutes tips into the next message (boundary)")
#     check(readiness_message(180), "Several acts still need confirmation.", "180 minutes is the top of that range (boundary)")
#     check(readiness_message(181), "Line-up needs urgent attention.", "181 minutes tips into urgent (boundary)")
 
 
# def test_total_scheduled_minutes():
#     acts = create_starter_acts()

#     check(total_scheduled_minutes(acts), 140, "total minutes for the starter acts")
#     check(total_scheduled_minutes([]), 0, "total minutes for an empty list of acts")
 
 
# def test_unconfirmed_minutes_and_confirmed_count():
#     acts = create_starter_acts()

#     check(unconfirmed_minutes(acts), 55, "unconfirmed minutes for the starter acts")
#     check(count_confirmed_acts(acts), 2, "number of confirmed acts in the starter data")
 
 
# def test_find_act_index_by_name():
#     acts = create_starter_acts()
    
#     check(find_act_index_by_name(acts, "Quiet Volcano"), 2, "find an act that exists")
#     check(find_act_index_by_name(acts, "Test Act"), -1, "find an act that does not exist")
 
 
# def test_find_acts_for_stage():
#     acts = create_starter_acts()

#     main_acts = find_acts_for_stage(acts, "Main")
#     check(len(main_acts), 2, "two acts are booked on the Main stage")

#     empty_acts = find_acts_for_stage(acts, "Test Act")
#     check(len(empty_acts), 0, "no acts are found for a stage that has none")
 
 
# def test_mark_act_as_confirmed_updates_the_record():
#     acts = create_starter_acts()
#     index = find_act_index_by_name(acts, "Laser Koala")
#     check(acts[index].confirmed, False, "Laser Koala starts out unconfirmed")
 
#     acts[index].confirmed = True
#     check(acts[index].confirmed, True, "Laser Koala is confirmed after being updated")


# def run_tests():
#     print("Running tests...")
#     test_readiness_message_boundaries()
#     test_total_scheduled_minutes()
#     test_unconfirmed_minutes_and_confirmed_count()
#     test_find_act_index_by_name()
#     test_find_acts_for_stage()
#     test_mark_act_as_confirmed_updates_the_record()
#     print("Tests finished.")
