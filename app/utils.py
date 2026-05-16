def rag_status(score):
    if score >= 0.7:
        return "🟢 Good"
    elif score >= 0.4:
        return "🟡 Average"
    else:
        return "🔴 Poor"