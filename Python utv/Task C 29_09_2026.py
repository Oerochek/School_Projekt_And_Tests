time_sleeping = float(input('How much time do you sleep at night in hour: '))
if (time_sleeping <= 5):
    print('Du burde nok sove mer')
elif ((time_sleeping >= 6) and (time_sleeping <= 8)):
    print('Det høres ganske normalt ut')
elif (time_sleeping > 8):
    print('Du har fått mye søvn')
