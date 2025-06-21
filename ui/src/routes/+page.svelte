<script lang="ts">
	import type { PageProps } from './$types';
	import Ticket from '$lib/components/Ticket.svelte';

	let { data }: PageProps = $props();

	let ratings = new Map(data.tickets.map((t) => [t.iid, null]));
</script>

<div class="m-auto w-1/2 p-4 text-center">
	<h1 class="mb-8 text-3xl font-bold">Ticket Estimation</h1>

	{#each data.tickets as ticket}
		{@const rating = ratings.get(ticket.iid)}
		{#if rating !== undefined}
			<Ticket {ticket} {rating} />
		{/if}
	{/each}
</div>
