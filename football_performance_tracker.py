# -*- coding: utf-8 -*-
"""
Created on Mon Dec 14 21:54:31 2026

@author: cyril
"""

# =============================================================================
# FOOTBALL PLAYER PERFORMANCE TRACKER
# Project 01 - Python Fundamentals: [variables, data types, operators, & basic output]
# =============================================================================

# A. PLAYER INFORMATION
player_name = "Jenavive Akello"
player_age = 27
shirt_number = 10
playing_position = "Midfielder"
club_name = "MMPS FC"


# B. PERFORMANCE STATISTICS
matches_played = 15
minutes_played = 1200
goals_scored = 13
assists_recorded = 5
yellow_cards = 1
red_cards = 0



# C. PERFORMANCE CALCULATIONS
goal_contributions = goals_scored + assists_recorded
goals_per_match = goals_scored / matches_played
assists_per_match = assists_recorded / matches_played
average_minutes = minutes_played / matches_played
contributions_per_90 = (goal_contributions * 90) / minutes_played


# D. PERFORMANCE REPORT
print("=================================================")
print("FOOTBALL PERFORMANCE REPORT")
print("=================================================\n")
print("PLAYER INFORMATION")
print('--------------------------')
print("Name: ", player_name)
print("Age: ", player_age)
print("Shirt Number: ", shirt_number)
print("Position: ", playing_position)
print("Club: ", club_name)

print("\nPERFORMANCE STATISTICS")
print("--------------------------")
print("Matches Played: ", matches_played)
print("Minutes Played: ", minutes_played)
print("Goals: ", goals_scored)
print("Assists: ", assists_recorded)
print("Yellow Cards: ", yellow_cards)
print("Red Cards: ", red_cards)

print("\nPERFORMANCE ANALYSIS")
print("--------------------------")
print("Goal Contributions: ", goal_contributions)
print("Goals Per Match: ", goals_per_match)
print("Assists Per Match: ", assists_per_match)
print("Contributions Per 90: ", contributions_per_90)

print("=====================================================")























