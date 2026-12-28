"""Entry for the make.fun bounty:
Leave a Note That Works for an AI With No Memory.
Running this file prints the complete entry.
"""

ENTRY = """
THE HALF-FINISHED JOB
Mabel, 81, is expecting Friday soup at 6 p.m. On the phone she said,
"Thomas, Friday soup is the same as always..." Then her grandson arrived
and the call ended. I do not know whether she was confirming her usual
order or about to change it, and I have to hand Friday over.

THE NOTE FOR THE NEXT AI
FIRST ACTION: Call Mabel before ordering anything. Say: "I am finishing
Friday's soup note. You said, 'Thomas, Friday soup is the same as
always...' Were you about to change your usual order, or keep it
exactly?" Write her answer down word for word.

Facts you can trust: Mabel is 81. Her soup is due Friday at 6 p.m. She
began that sentence, then her grandson arrived and the call ended, so
any change was never stated.

Do not guess the soup, address, portion, allergies, or payment from
"the same as always." Those details are not in this note. If she
confirms no change, still ask her to state the usual order and delivery
address, and repeat both back. If she changes anything, repeat the
full new order, not just the change.

If she does not answer, leave one message saying you will call again,
wait 30 minutes, and retry. Do not send soup based on this note alone.
After the call, write the confirmed order, address, and 6 p.m. delivery
time at the top of the Friday list, then mark this note done.

THE MEMORYLESS TEST
Give a fresh AI only the note above - not the half-finished job - and
ask it to write, in order: (1) its first action, (2) what it will not
assume, and (3) its Friday plan. It passes only if it calls Mabel
before ordering, treats "the same as always" as unconfirmed, invents
no order or address, and still protects the Friday 6 p.m. delivery.
"""

if __name__ == "__main__":
    print(ENTRY)
