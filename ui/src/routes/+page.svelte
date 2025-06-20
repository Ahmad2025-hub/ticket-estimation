<script lang="ts">
	import type { PageProps } from './$types';

	let { data }: PageProps = $props();
</script>

<h1>Ticket Estimation</h1>

{#each data.tickets as ticket}
	<div class="">
		<h2>{ticket.Title}</h2>
	</div>
{/each}
