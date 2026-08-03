# Exemplar: clipped desktop navigation

## Problem

A horizontal desktop bar shows three destinations but the third is partially clipped on a phone.

## Decision

1. Classify the destinations as global peers.
2. Measure frequency and labels.
3. If the set is small and stable, use labelled bottom or compact tab navigation.
4. If larger, keep the top destinations and use a labelled More/drawer path.
5. Keep current location visible and preserve deep-link/back behavior.

## Failure

Hiding overflow or shortening labels without preserving meaning.
